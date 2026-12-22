#!/usr/bin/env python3
"""Build a steering committee pack (.pptx) from a pack spec.

Usage:
    python build_deck.py spec.json out.pptx
    python build_deck.py spec.json out.pptx --profile "<profiles folder>/<Company>/profile.json"

Without --profile the pack uses the default look (Ink 2). With a profile it is
built inside the company's own PowerPoint template (its masters, layouts, theme
fonts and colours), with the report's content blocks drawn in the content area.

The spec format is described in references/pack-spec.md.
"""
import argparse, copy, datetime as dt, json, math, os, shutil, sys, tempfile, zipfile

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_PATTERN
from pptx.enum.shapes import MSO_SHAPE, PP_PLACEHOLDER
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt
from lxml import etree

PX = 6350  # EMU per design pixel on a 1920 x 1080 canvas (13.333 in wide)

DEFAULT_THEME = {
    "colors": {
        "ink": "1A2433", "primary": "1F3A5F", "accent": "2563EB", "accent_tint": "E8EFFD",
        "muted": "5B6775", "panel": "F3F5F8", "rule": "D5DAE1", "data": "A7B0BB",
        "paper": "FDFDFB", "on_dark": "FDFDFB", "on_dark_muted": "C9D6E8",
        "on": "15803D", "risk": "D97706", "off": "B91C1C",
    },
    "fonts": {"heading": "Georgia", "body": "Arial"},
}

STATUS = {
    "on_track": ("oval", "on", "On track"),
    "at_risk": ("tri", "risk", "At risk"),
    "off_track": ("square", "off", "Off track"),
    "not_started": ("ring", "muted", "Not started"),
    "complete": ("tick", "ink", "Complete"),
}
TREND = {"up": "\u2191", "down": "\u2193", "flat": "\u2192"}


def rgb(h):
    return RGBColor.from_string(h.strip("#").upper())


def unstyle(shape):
    """Drop the theme style reference so no shadow, line or fill is inherited from the theme."""
    st = shape._element.find(qn("p:style"))
    if st is not None:
        shape._element.remove(st)
    return shape


# Wider typefaces wrap sooner. Factor is relative to Arial; unknown fonts get a small safety margin.
FONT_WIDTH = {"arial": 1.0, "helvetica": 1.0, "georgia": 1.0, "calibri": 0.92, "aptos": 0.97, "segoe ui": 1.0,
              "verdana": 1.22, "tahoma": 1.04, "trebuchet ms": 1.0, "century gothic": 1.12, "open sans": 1.06,
              "montserrat": 1.14, "lato": 0.98, "roboto": 0.98, "source sans pro": 0.94, "times new roman": 0.9}
WIDTH_K = {"body": 1.0, "heading": 1.0}


def set_font_widths(theme):
    for role in ("body", "heading"):
        WIDTH_K[role] = FONT_WIDTH.get(theme["fonts"][role].strip().lower(), 1.06)


def est_lines(text, width_px, size_px, bold=False, serif=False):
    """Rough line count for wrapped text. Errs on the high side."""
    if not text:
        return 1
    k = (0.56 if bold else 0.52) * WIDTH_K["body"]
    if serif:
        k = 0.50 * WIDTH_K["heading"]
    per_line = max(4, int(width_px / (size_px * k)))
    lines = 0
    for para in str(text).split("\n"):
        words, cur = para.split(" "), 0
        n = 1
        for w in words:
            if cur and cur + 1 + len(w) > per_line:
                n += 1
                cur = len(w)
            else:
                cur += (1 if cur else 0) + len(w)
        lines += n
    return lines


def plain(text):
    if isinstance(text, list):
        return "".join(r[0] if isinstance(r, (list, tuple)) else r for r in text)
    return str(text)


class Ctx:
    """Maps design pixels to slide EMU. (ox, oy) is the origin, sc is EMU per design px."""

    def __init__(self, slide, theme, ox, oy, sc):
        self.slide, self.t, self.ox, self.oy, self.sc = slide, theme, ox, oy, sc

    def shifted(self, dx, dy):
        return Ctx(self.slide, self.t, self.ox + self.e(dx), self.oy + self.e(dy), self.sc)

    def e(self, v):
        return int(round(v * self.sc))

    def col(self, name):
        return rgb(self.t["colors"].get(name, name))

    def pt(self, px):
        return Pt(max(6.0, round(px * 0.5 * self.sc / PX, 1)))

    # ---- text -----------------------------------------------------------
    def text(self, x, y, w, h, text, px=24, color="ink", bold=False, font="body",
             align="l", anchor="t", spacing=None, line=1.3):
        tb = self.slide.shapes.add_textbox(self.ox + self.e(x), self.oy + self.e(y), self.e(w), self.e(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.auto_size = MSO_AUTO_SIZE.NONE
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
        paras = text if isinstance(text, list) and text and isinstance(text[0], list) else [text]
        for i, para in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
            p.line_spacing = line
            runs = para if isinstance(para, list) else [(para, {})]
            for r in runs:
                txt, opt = (r, {}) if isinstance(r, str) else (r[0], r[1] if len(r) > 1 else {})
                run = p.add_run()
                run.text = txt
                f = run.font
                f.size = self.pt(opt.get("px", px))
                f.bold = opt.get("bold", bold)
                f.name = self.t["fonts"][opt.get("font", font)]
                f.color.rgb = self.col(opt.get("color", color))
                if spacing:
                    run._r.get_or_add_rPr().set("spc", str(int(spacing * 100 * self.sc / PX)))
        return tb

    # ---- shapes ---------------------------------------------------------
    def box(self, x, y, w, h, fill="panel", line=None, line_px=2, shape=MSO_SHAPE.RECTANGLE):
        s = self.slide.shapes.add_shape(shape, self.ox + self.e(x), self.oy + self.e(y),
                                        max(1, self.e(w)), max(1, self.e(h)))
        unstyle(s)
        if fill is None:
            s.fill.background()
        else:
            s.fill.solid()
            s.fill.fore_color.rgb = self.col(fill)
        if line is None:
            s.line.fill.background()
        else:
            s.line.color.rgb = self.col(line)
            s.line.width = Emu(self.e(line_px))
        return s

    def status_shape(self, status, x, y, size):
        kind, colour, _ = STATUS[status]
        if kind == "oval":
            return self.box(x, y, size, size, colour, shape=MSO_SHAPE.OVAL)
        if kind == "tri":
            return self.box(x, y, size, size, colour, shape=MSO_SHAPE.ISOSCELES_TRIANGLE)
        if kind == "square":
            return self.box(x, y, size, size, colour)
        if kind == "ring":
            return self.box(x + 2, y + 2, size - 4, size - 4, None, line=colour, line_px=4, shape=MSO_SHAPE.OVAL)
        pts = [(0, 55), (15, 40), (38, 62), (85, 10), (100, 25), (38, 90)]
        fb = self.slide.shapes.build_freeform(self.ox + self.e(x + pts[0][0] * size / 100),
                                              self.oy + self.e(y + pts[0][1] * size / 100))
        fb.add_line_segments([(self.ox + self.e(x + px_ * size / 100), self.oy + self.e(y + py_ * size / 100))
                              for px_, py_ in pts[1:]], close=True)
        s = unstyle(fb.convert_to_shape())
        s.fill.solid(); s.fill.fore_color.rgb = self.col(colour); s.line.fill.background()
        return s

    def diamond(self, cx, cy, size, kind):
        s = self.slide.shapes.add_shape(MSO_SHAPE.DIAMOND, self.ox + self.e(cx - size / 2),
                                        self.oy + self.e(cy - size / 2), self.e(size), self.e(size))
        unstyle(s)
        s.line.color.rgb = self.col("primary")
        s.line.width = Emu(self.e(2.5))
        if kind == "baseline":
            s.fill.solid(); s.fill.fore_color.rgb = self.col("paper")
        elif kind == "actual":
            s.fill.solid(); s.fill.fore_color.rgb = self.col("primary")
        else:  # forecast: hatched
            s.fill.patterned()
            s.fill.pattern = MSO_PATTERN.WIDE_UPWARD_DIAGONAL
            s.fill.fore_color.rgb = self.col("primary")
            s.fill.back_color.rgb = self.col("paper")
        return s

    # ---- composite blocks ----------------------------------------------
    def pill(self, status, x, y, px=28, color="ink", font="body", bold=True, word=None, shape_px=None):
        size = shape_px or px
        self.status_shape(status, x, y + (px * 1.18 - size) / 2, size)
        self.text(x + size + 14, y, 600, px * 1.2, word or STATUS[status][2], px=px, color=color, bold=bold,
                  font=font, line=1.0)

    def callout(self, x, y, w, text, label=None):
        lines = est_lines(plain(text), w - 64, 24)
        h = 40 + lines * 32 + (38 if label else 0)
        self.box(x, y, w, h, "panel")
        self.box(x, y, 8, h, "accent")
        ty = y + 20
        if label:
            self.text(x + 36, ty, w - 64, 32, label.upper(), px=24, color="primary", bold=True, spacing=2)
            ty += 38
        self.text(x + 36, ty, w - 64, lines * 32 + 4, text, px=24, line=1.3)
        return h

    def dark(self, x, y, w, h, items):
        """items: list of (kind, text) where kind is label | num | text | gap."""
        self.box(x, y, w, h, "primary")
        ty = y + 26
        for kind, txt in items:
            if kind == "gap":
                ty += 18
            elif kind == "label":
                self.text(x + 32, ty, w - 64, 32, str(txt).upper(), px=24, color="on_dark_muted", bold=True, spacing=2)
                ty += 40
            elif kind == "num":
                self.text(x + 32, ty, w - 64, 84, txt, px=72, color="on_dark", font="heading", line=1.0)
                ty += 90
            else:
                n = est_lines(txt, w - 64, 24)
                self.text(x + 32, ty, w - 64, n * 32 + 4, txt, px=24, color="on_dark")
                ty += n * 32 + 8
        return ty - y + 18

    def table(self, x, y, w, columns, rows, widths=None, focus_col=None, highlights=(), bold_first_col=False,
              bold_cells=(), px=24):
        """columns: header strings. rows: list of lists. widths: design px per column.
        focus_col: index of the recommended column. highlights / bold_cells: (row, col), 0-based body rows."""
        n = len(columns)
        if not widths:
            widths = [w / n] * n
        tot = float(sum(widths))
        widths = [wd * w / tot for wd in widths]
        pad_x, pad_y = 15, 10
        heights = []
        for r in [columns] + rows:
            lines = max(est_lines(plain(c), widths[i] - 2 * pad_x, px, bold=True) for i, c in enumerate(r))
            heights.append(lines * px * 1.3 + 2 * pad_y)
        gf = self.slide.shapes.add_table(len(rows) + 1, n, self.ox + self.e(x), self.oy + self.e(y),
                                         self.e(w), self.e(sum(heights)))
        tbl = gf.table
        tblPr = tbl._tbl.tblPr
        for a in ("firstRow", "bandRow"):
            tblPr.set(a, "0")
        sid = tblPr.find(qn("a:tableStyleId"))
        if sid is None:
            sid = etree.SubElement(tblPr, qn("a:tableStyleId"))
        sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"  # No Style, No Grid
        for i, wd in enumerate(widths):
            tbl.columns[i].width = self.e(wd)
        hl, bc = {tuple(h) for h in highlights}, {tuple(b) for b in bold_cells}
        for ri, r in enumerate([columns] + rows):
            tbl.rows[ri].height = self.e(heights[ri])
            for ci in range(n):
                cell = tbl.cell(ri, ci)
                val = r[ci] if ci < len(r) else ""
                head, body_r = ri == 0, ri - 1
                focus = focus_col is not None and ci == focus_col
                if head:
                    fill, colour, bold = ("accent", "on_dark", True) if focus else ("panel", "ink", True)
                else:
                    marked = focus or (body_r, ci) in hl
                    fill = "accent_tint" if marked else "paper"
                    colour = "ink"
                    bold = (bold_first_col and ci == 0) or (body_r, ci) in bc or ((body_r, ci) in hl)
                cell.fill.solid(); cell.fill.fore_color.rgb = self.col(fill)
                cell.margin_left = cell.margin_right = self.e(pad_x)
                cell.margin_top = cell.margin_bottom = self.e(pad_y)
                cell.vertical_anchor = MSO_ANCHOR.TOP
                tf = cell.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                run = p.add_run(); run.text = plain(val)
                run.font.size = self.pt(px); run.font.bold = bold
                run.font.name = self.t["fonts"]["body"]; run.font.color.rgb = self.col(colour)
                self._cell_rule(cell)
        return sum(heights)

    def _cell_rule(self, cell):
        tcPr = cell._tc.get_or_add_tcPr()
        for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
            for old in tcPr.findall(qn(tag)):
                tcPr.remove(old)
        anchor = tcPr.find(qn("a:solidFill"))
        def ln(tag, visible):
            el = etree.Element(qn(tag))
            if visible:
                el.set("w", str(max(6350, self.e(1.5)))); el.set("cap", "flat"); el.set("cmpd", "sng"); el.set("algn", "ctr")
                sf = etree.SubElement(el, qn("a:solidFill"))
                c = etree.SubElement(sf, qn("a:srgbClr")); c.set("val", self.t["colors"]["rule"])
            else:
                el.set("w", "0"); etree.SubElement(el, qn("a:noFill"))
            return el
        els = [ln("a:lnL", False), ln("a:lnR", False), ln("a:lnT", False), ln("a:lnB", True)]
        for i, el in enumerate(els):
            tcPr.insert(i, el)


# ---------------------------------------------------------------------------
# Slide archetypes. Each draws inside a content box 1680 design px wide and
# about 680 design px tall, origin at the top-left of the content area.
# ---------------------------------------------------------------------------

def a_decision(c, s):
    t = s["table"]
    cols, rows = t["columns"], t["rows"]
    rec = t.get("recommended")
    wide = len(cols) >= 4
    dl = s.get("deadline", {})
    items = [("label", dl.get("label", "If no decision"))]
    if dl.get("big"):
        items.append(("num", dl["big"]))
    items.append(("text", dl.get("text", "")))
    if s.get("how"):
        items += [("gap", ""), ("label", s["how"].get("label", "How to decide")), ("text", s["how"].get("text", ""))]
    if wide:
        widths = t.get("widths") or [250] + [476] * (len(cols) - 1)
        h = c.table(0, 0, 1680, cols, rows, widths=widths, focus_col=rec, bold_first_col=True,
                    bold_cells=t.get("bold_cells", ()))
        y = h + 24
        why = s.get("why", {})
        ch = est_lines(why.get("text", ""), 1080 - 64, 24) * 32 + 78
        dh = sum(est_lines(x[1], 496, 24) * 32 + 8 if x[0] == "text" else {"label": 40, "num": 90, "gap": 18}[x[0]] for x in items) + 52
        hh = max(ch, dh)
        c.callout(0, y, 1080, why.get("text", ""), why.get("label", "Why this option"))
        c.dark(1120, y, 560, hh, items)
    else:
        widths = t.get("widths") or [240] + [420] * (len(cols) - 1)
        h = c.table(0, 0, 1080, cols, rows, widths=widths, focus_col=rec, bold_first_col=True,
                    bold_cells=t.get("bold_cells", ()))
        y = h + 24
        if s.get("why"):
            y += c.callout(0, y, 1080, s["why"].get("text", ""), s["why"].get("label")) + 20
        if s.get("noting"):
            c.callout(0, y, 1080, s["noting"].get("text", ""), s["noting"].get("label", "For noting, no decision needed"))
        dh = sum(est_lines(x[1], 496, 24) * 32 + 8 if x[0] == "text" else {"label": 40, "num": 90, "gap": 18}[x[0]] for x in items) + 52
        c.dark(1120, 0, 560, max(dh, h), items)


def a_summary(c, s):
    hero = s["hero"]
    hh = 242
    c.box(0, 0, 1680, hh, "primary")
    c.text(36, 26, 440, 32, "OVERALL STATUS", px=24, color="on_dark_muted", bold=True, spacing=2)
    c.pill(hero["status"], 36, 64, px=72, color="on_dark", font="heading", bold=False, shape_px=44)
    ty = 156
    trend = hero.get("trend")
    if trend:
        c.text(36, ty, 460, 32, trend, px=24, color="on_dark"); ty += 36
    if hero.get("confidence"):
        c.text(36, ty, 460, 32, "Delivery confidence: " + hero["confidence"], px=24, color="on_dark")
    figs = hero.get("figures", [])[:3]
    x = 520
    for f in figs:
        c.box(x, 26, 2, 170, "on_dark_muted")
        c.text(x + 40, 26, 320, 32, str(f.get("label", "")).upper(), px=24, color="on_dark_muted", bold=True, spacing=2)
        c.text(x + 40, 60, 330, 84, str(f.get("value", "")), px=72, color="on_dark", font="heading", line=1.0)
        c.text(x + 40, 156, 320, 70, f.get("note", ""), px=24, color="on_dark")
        x += 382
    tiles = s.get("tiles", [])[:5]
    y = hh + 22
    n = max(1, len(tiles))
    tw = (1680 - 20 * (n - 1)) / n
    th = 60 + 44 + 36 + max(est_lines(t.get("basis", ""), tw - 44, 24) for t in tiles) * 32 + 22 if tiles else 0
    for i, tl in enumerate(tiles):
        tx = i * (tw + 20)
        c.box(tx, y, tw, th, "panel")
        c.box(tx, y, tw, 8, STATUS[tl["status"]][1])
        c.text(tx + 22, y + 28, tw - 44, 32, str(tl["name"]).upper(), px=24, color="primary", bold=True, spacing=2)
        c.pill(tl["status"], tx + 22, y + 66, px=28)
        c.text(tx + 22, y + 108, tw - 44, 32, tl.get("trend", ""), px=24, color="muted")
        c.text(tx + 22, y + 144, tw - 44, th - 150, tl.get("basis", ""), px=24)
    y += th + 22
    ch = s.get("changed", [])[:4]
    if ch:
        c.text(0, y, 1680, 32, str(s.get("changed_label", "Changed since the last meeting")).upper(), px=24,
               color="primary", bold=True, spacing=2)
        for i, item in enumerate(ch):
            c.text((i % 2) * 860, y + 40 + (i // 2) * 38, 820, 34, item, px=24)


def _dmy(d):
    return f"{d.day} {d:%b %Y}"  # %-d fails on Windows


def _d(v):
    return dt.date.fromisoformat(v)


def a_schedule(c, s):
    ms = s["milestones"]
    start, end = _d(s["axis"]["start"]), _d(s["axis"]["end"])
    name_w, chart_w = 280, 1094
    span = (end - start).days or 1
    xof = lambda d: name_w + (_d(d) - start).days * chart_w / span
    # legend
    lx = 0
    for kind, label in (("baseline", "Baseline"), ("actual", "Actual"), ("forecast", "Forecast")):
        c.diamond(lx + 15, 15, 28, kind)
        c.text(lx + 42, 0, 150, 32, label, px=24, color="muted")
        lx += 60 + len(label) * 13 + 40
    if s.get("today"):
        c.box(lx, 0, 4, 30, "accent")
        c.text(lx + 16, 0, 420, 32, "Today, " + _dmy(_d(s["today"])), px=24, color="muted")
    # month labels
    y0 = 46
    m = dt.date(start.year, start.month, 1)
    while m <= end:
        if m >= start:
            c.text(xof(m.isoformat()) + 6, y0, 110, 32, m.strftime("%b"), px=24, color="muted")
        m = dt.date(m.year + (m.month == 12), m.month % 12 + 1, 1)
    y = y0 + 40
    lane_h = min(76, (680 - y - 130) / max(1, len(ms)))
    for i, mm in enumerate(ms):
        ly = y + i * lane_h
        if mm.get("focus"):
            c.box(name_w, ly, chart_w, lane_h, "accent_tint")
        c.box(name_w, ly, chart_w, 2, "rule")
        c.text(0, ly, name_w - 10, lane_h, mm["name"], px=28, bold=bool(mm.get("focus")), anchor="m")
        cy = ly + lane_h / 2
        b = mm.get("baseline")
        done = mm.get("actual")
        f = done or mm.get("forecast")
        if b and f and b != f:
            x1, x2 = sorted((xof(b), xof(f)))
            c.box(x1, cy - 4, x2 - x1, 8, "data")
        if b and b != f:
            c.diamond(xof(b), cy, 28, "baseline")
        if f:
            c.diamond(xof(f), cy, 28, "actual" if done else "forecast")
        if mm.get("status"):
            c.status_shape(mm["status"], name_w + chart_w + 16, cy - 11, 22)
        c.text(name_w + chart_w + 50, ly, 256, lane_h, mm.get("label", ""), px=24, bold=bool(mm.get("focus")), anchor="m")
    yb = y + len(ms) * lane_h
    c.box(name_w, yb, chart_w, 2, "rule")
    if s.get("today"):
        c.box(xof(s["today"]) - 1, y, 3, yb - y, "accent")
    if s.get("note"):
        c.callout(0, yb + 24, 1680, s["note"])


def a_budget(c, s):
    kp = s.get("kpis", [])[:4]
    n = max(1, len(kp))
    kw = (1680 - 20 * (n - 1)) / n
    kh = 236
    for i, k in enumerate(kp):
        kx = i * (kw + 20)
        focus = bool(k.get("focus"))
        c.box(kx, 0, kw, kh, "accent" if focus else "panel")
        fg = "on_dark" if focus else "ink"
        c.text(kx + 28, 22, kw - 56, 32, str(k["label"]).upper(), px=24, color="on_dark" if focus else "primary",
               bold=True, spacing=2)
        c.text(kx + 28, 56, kw - 56, 84, k["value"], px=72, color=fg, font="heading", line=1.0)
        ny = 148
        if k.get("status"):
            sh = c.status_shape(k["status"], kx + 28, ny + 3, 26)
            if focus:
                sh.line.color.rgb = c.col("on_dark"); sh.line.width = Emu(c.e(3))
            c.text(kx + 68, ny, kw - 96, 70, k.get("note", STATUS[k["status"]][2]), px=24, color=fg if focus else "muted")
        else:
            c.text(kx + 28, ny, kw - 56, 70, k.get("note", ""), px=24, color=fg if focus else "muted")
    b = s.get("bars")
    y = kh + 34
    if b:
        fmt = b.get("format", "${:.2f}m")
        approved, actual, ftc = b["approved"], b["actual"], b["forecast_to_complete"]
        scale = 1000 / (max(approved, actual + ftc) * 1.04)
        c.text(0, y, 290, 48, b.get("approved_label", "Approved budget"), px=24, anchor="m")
        c.box(300, y, approved * scale, 48, "paper", line="primary", line_px=3)
        c.text(300 + approved * scale + 18, y, 300, 48, fmt.format(approved), px=24, bold=True, anchor="m")
        y += 66
        c.text(0, y, 290, 48, b.get("forecast_label", "Actual plus forecast"), px=24, anchor="m")
        c.box(300, y, actual * scale, 48, "primary")
        c.text(316, y, actual * scale - 20, 48, "Actual " + fmt.format(actual), px=24, color="on_dark", anchor="m")
        h = c.box(300 + actual * scale, y, ftc * scale, 48, "paper", line="primary", line_px=2)
        h.fill.patterned(); h.fill.pattern = MSO_PATTERN.WIDE_UPWARD_DIAGONAL
        h.fill.fore_color.rgb = c.col("primary"); h.fill.back_color.rgb = c.col("paper")
        c.text(300 + (actual + ftc) * scale + 18, y, 300, 48, fmt.format(actual + ftc), px=24, bold=True, anchor="m")
        y += 62
        c.text(300, y, 1380, 32, b.get("legend", "Solid is actual spend. Hatched is the {} forecast to complete. "
               "The outline is the approved budget.").format(fmt.format(ftc)), px=24, color="muted")
        y += 54
    if s.get("note"):
        c.callout(0, y, 1680, s["note"])


def _one_table(c, x, y, w, t):
    if t.get("label"):
        c.text(x, y, w, 32, str(t["label"]).upper(), px=24, color="primary", bold=True, spacing=2)
        y += 46
    h = c.table(x, y, w, t["columns"], t["rows"], widths=t.get("widths"), highlights=t.get("highlights", ()),
                bold_first_col=t.get("bold_first_col", False), bold_cells=t.get("bold_cells", ()))
    return y + h


def a_table(c, s):
    y = _one_table(c, 0, 0, 1680, s["table"])
    if s.get("note"):
        if s.get("note_style") == "plain":
            c.text(0, y + 22, 1680, 70, s["note"], px=24, color="muted")
        else:
            c.callout(0, y + 24, 1680, s["note"])


def a_two_tables(c, s):
    lw = s.get("left_width", 960)
    y1 = _one_table(c, 0, 0, lw, s["left"])
    y2 = _one_table(c, lw + 40, 0, 1680 - lw - 40, s["right"])
    if s.get("note"):
        c.callout(0, max(y1, y2) + 28, 1680, s["note"])


def a_points(c, s):
    """One to three columns of short points under labels, with an optional lead sentence and note."""
    y = 0
    if s.get("lead"):
        n = est_lines(s["lead"], 1680, 28)
        c.text(0, 0, 1680, n * 40 + 6, s["lead"], px=28, line=1.35)
        y = n * 40 + 28
    cols = s.get("columns", [])[:3]
    n = max(1, len(cols))
    cw = (1680 - 40 * (n - 1)) / n
    bottoms = []
    for i, col in enumerate(cols):
        x, cy = i * (cw + 40), y
        focus = bool(col.get("focus"))
        c.box(x, cy, cw, 6, "accent" if focus else "rule")
        c.text(x, cy + 20, cw, 32, str(col.get("label", "")).upper(), px=24, color="primary", bold=True, spacing=2)
        cy += 66
        for item in col.get("items", []):
            lines = est_lines(plain(item), cw - 34, 24)
            c.box(x, cy + 11, 10, 10, "muted")
            c.text(x + 30, cy, cw - 34, lines * 32 + 4, item, px=24)
            cy += lines * 32 + 14
        bottoms.append(cy)
    if s.get("note"):
        c.callout(0, max(bottoms or [y]) + 20, 1680, s["note"])


ARCHETYPES = {"points": a_points, "decision": a_decision, "summary": a_summary, "schedule": a_schedule, "budget": a_budget,
              "table": a_table, "two_tables": a_two_tables}


# ---------------------------------------------------------------------------
# Frames: default look, or a company template
# ---------------------------------------------------------------------------

def title_runs(s):
    """Title as runs, with the focus phrase marked."""
    title, focus = s.get("title", ""), s.get("title_focus")
    if focus and focus in title:
        a, b = title.split(focus, 1)
        return [r for r in [(a, {}), (focus, {"color": "accent"}), (b, {})] if r[0]]
    return [(title, {})]


def footer(c, y, meta, s, page):
    c.text(0, y, 1180, 32, s.get("source", ""), px=24 if c.sc >= PX * 0.8 else 26, color="muted")
    c.text(1200, y, 400, 32, meta.get("classification", ""), px=24, color="muted", align="r")
    c.text(1620, y, 60, 32, str(page), px=24, color="muted", align="r")


class DefaultFrame:
    def __init__(self, theme, meta):
        self.t, self.meta = theme, meta
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = 1920 * PX, 1080 * PX
        self.blank = self.prs.slide_layouts[6]

    def _slide(self, bg):
        sl = self.prs.slides.add_slide(self.blank)
        fill = sl.background.fill
        fill.solid(); fill.fore_color.rgb = rgb(self.t["colors"][bg])
        return sl

    def cover(self, s):
        sl = self._slide("primary")
        c = Ctx(sl, self.t, 120 * PX, 128 * PX, PX)
        m = self.meta
        c.text(0, 0, 1680, 32, str(s.get("eyebrow", "Steering committee pack")).upper(), px=24, color="on_dark_muted",
               bold=True, spacing=4)
        c.text(0, 76, 1680, 110, m.get("project", ""), px=88, color="on_dark", font="heading", line=1.0)
        y = 236
        if s.get("status"):
            c.pill(s["status"], 0, y, px=48, color="on_dark", font="heading", bold=False, shape_px=44)
            y += 80
        n = est_lines(s.get("headline", ""), 1500, 48, serif=True)
        c.text(0, y, 1500, n * 60 + 10, s.get("headline", ""), px=48, color="on_dark_muted", font="heading", line=1.15)
        y += n * 60 + 70
        x = 0
        for label, key in (("Meeting", "meeting_date"), ("Data as at", "data_as_at"), ("Prepared by", "prepared_by"),
                           ("Version", "version"), ("Classification", "classification")):
            if m.get(key):
                wdt = max(len(label) * 20, len(str(m[key])) * 16) + 72
                c.text(x, y, wdt, 32, label.upper(), px=24, color="on_dark_muted", bold=True, spacing=2)
                c.text(x, y + 38, wdt, 40, str(m[key]), px=28, color="on_dark")
                x += wdt

    def content(self, s, page):
        sl = self._slide("paper")
        full = Ctx(sl, self.t, 120 * PX, 0, PX)
        full.text(0, 104, 1680, 32, str(s.get("eyebrow", "")).upper(), px=24, color="muted", bold=True, spacing=3)
        lines = est_lines(s.get("title", ""), 1680, 48, serif=True)
        full.text(0, 144, 1680, lines * 56 + 6, [title_runs(s)], px=48, font="heading", line=1.12)
        top = 144 + lines * 56 + 36
        footer(full, 986, self.meta, s, page)
        return full.shifted(0, top)

    def save(self, path):
        self.prs.save(path)


def open_template(path):
    """Open a .pptx or .potx. python-pptx refuses .potx, so patch the content type in a copy."""
    if path.lower().endswith(".potx"):
        tmp = tempfile.mkdtemp()
        out = os.path.join(tmp, "template.pptx")
        with zipfile.ZipFile(path) as zin, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if item.filename == "[Content_Types].xml":
                    data = data.replace(b"presentationml.template.main+xml", b"presentationml.presentation.main+xml")
                zout.writestr(item, data)
        path = out
    return Presentation(path)


class CompanyFrame:
    """Builds inside the company's template: its masters, layouts, theme."""

    def __init__(self, theme, meta, profile, profile_dir):
        self.t, self.meta, self.p = theme, meta, profile
        tpl = profile["template"]["file"]
        if not os.path.isabs(tpl):
            tpl = os.path.join(profile_dir, tpl)
        self.prs = open_template(tpl)
        ids = self.prs.slides._sldIdLst
        for sld in list(ids):
            self.prs.part.drop_rel(sld.rId)
            ids.remove(sld)
        lay = profile["template"].get("layouts", {})
        self.cover_layout = self._layout(lay.get("cover"), cover=True)
        self.content_layout = self._layout(lay.get("content"), cover=False)

    def _layout(self, name, cover):
        layouts = list(self.prs.slide_layouts)
        if name:
            for l in layouts:
                if l.name == name:
                    return l
            raise SystemExit(f"Layout '{name}' named in the profile is not in the template. "
                             f"Available: {[l.name for l in layouts]}")
        def types(l):
            return [ph.placeholder_format.type for ph in l.placeholders]
        if cover:
            for l in layouts:
                if PP_PLACEHOLDER.CENTER_TITLE in types(l):
                    return l
            return layouts[0]
        best, score = None, 99
        for l in layouts:
            ts = types(l)
            if PP_PLACEHOLDER.TITLE in ts:
                extra = len([t for t in ts if t in (PP_PLACEHOLDER.BODY, PP_PLACEHOLDER.OBJECT, PP_PLACEHOLDER.PICTURE,
                                                    PP_PLACEHOLDER.CHART, PP_PLACEHOLDER.TABLE)])
                if extra < score:
                    best, score = l, extra
        return best or layouts[-1]

    def _fill_title(self, shape, runs, autofit=True):
        tf = shape.text_frame
        tf.clear()
        p = tf.paragraphs[0]
        for txt, opt in runs:
            r = p.add_run(); r.text = txt
            if opt.get("color"):
                r.font.color.rgb = rgb(self.t["colors"][opt["color"]])
        if autofit:
            tf.word_wrap = True
            tf.auto_size = MSO_AUTO_SIZE.TEXT_TO_FIT_SHAPE

    def cover(self, s):
        sl = self.prs.slides.add_slide(self.cover_layout)
        m = self.meta
        title = sub = None
        for ph in sl.placeholders:
            t = ph.placeholder_format.type
            if t in (PP_PLACEHOLDER.CENTER_TITLE, PP_PLACEHOLDER.TITLE) and title is None:
                title = ph
            elif t in (PP_PLACEHOLDER.SUBTITLE, PP_PLACEHOLDER.BODY) and sub is None:
                sub = ph
        if title is not None:
            self._fill_title(title, [(m.get("project", ""), {})])
        status = STATUS[s["status"]][2] + ": " if s.get("status") else ""
        line2 = " \u00b7 ".join(str(x) for x in [s.get("eyebrow"), m.get("meeting_date"),
                                                 ("Data as at " + m["data_as_at"]) if m.get("data_as_at") else None,
                                                 m.get("version"), m.get("classification")] if x)
        if sub is not None:
            tf = sub.text_frame
            tf.clear()
            tf.paragraphs[0].add_run().text = status + s.get("headline", "")
            tf.add_paragraph().add_run().text = line2
            tf.word_wrap = True
            tf.auto_size = MSO_AUTO_SIZE.TEXT_TO_FIT_SHAPE
        for ph in list(sl.placeholders):
            if ph not in (title, sub) and not ph.has_text_frame or (ph not in (title, sub) and not ph.text_frame.text):
                ph._element.getparent().remove(ph._element)

    def content(self, s, page):
        sl = self.prs.slides.add_slide(self.content_layout)
        title = None
        for ph in list(sl.placeholders):
            if ph.placeholder_format.type in (PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE) and title is None:
                title = ph
            else:
                ph._element.getparent().remove(ph._element)
        W, H = self.prs.slide_width, self.prs.slide_height
        if title is not None:
            self._fill_title(title, title_runs(s))
            left, width = title.left, title.width
            top = title.top + title.height + int(H * 0.02)
        else:
            left, width, top = int(W * 0.06), int(W * 0.88), int(H * 0.2)
            tb = Ctx(sl, self.t, left, int(H * 0.07), width / 1680.0)
            tb.text(0, 0, 1680, 120, [title_runs(s)], px=48, font="heading", line=1.12)
        bottom = H - int(H * 0.05)
        for ph in self.content_layout.placeholders:
            if ph.placeholder_format.type in (PP_PLACEHOLDER.FOOTER, PP_PLACEHOLDER.SLIDE_NUMBER, PP_PLACEHOLDER.DATE):
                if ph.top and ph.top > H * 0.6:
                    bottom = min(bottom, ph.top)
        area = self.p["template"].get("content_area")
        if area:  # optional override in the profile, as fractions of the slide
            left, top = int(W * area["left"]), int(H * area["top"])
            width, bottom = int(W * area["width"]), int(H * (area["top"] + area["height"]))
        design_h = 44 + 684 + 46  # eyebrow, content, footer
        sc = min(width / 1680.0, (bottom - top) / float(design_h))
        ox = left + int((width - 1680 * sc) / 2) if self.p["template"].get("centre_content") else left
        r = Ctx(sl, self.t, ox, top, sc)
        r.text(0, 0, 1680, 32, str(s.get("eyebrow", "")).upper(), px=24, color="muted", bold=True, spacing=3)
        # footer sits at the real bottom of the content area, so taller templates give the content more room
        footer(r, max(design_h, (bottom - top) / sc) - 34, self.meta, s, page)
        return r.shifted(0, 44)

    def save(self, path):
        self.prs.save(path)


def merge_theme(profile):
    t = copy.deepcopy(DEFAULT_THEME)
    if profile:
        t["colors"].update({k: v.strip("#") for k, v in profile.get("colors", {}).items() if v})
        t["fonts"].update({k: v for k, v in profile.get("fonts", {}).items() if v})
    return t


def check_spec(spec):
    """Stop on the faults that would produce a misleading pack."""
    problems = []
    final = str(spec.get("meta", {}).get("version", "")).lower().find("final") >= 0
    blob = json.dumps(spec)
    if final and "DATA NEEDED" in blob.upper():
        problems.append("The pack is marked final but still contains DATA NEEDED markers.")
    for i, s in enumerate(spec.get("slides", []), 1):
        if s.get("type") != "cover":
            if not s.get("title"):
                problems.append(f"Slide {i} has no title.")
            elif len(s["title"]) > 140:
                problems.append(f"Slide {i} title is {len(s['title'])} characters; keep it under 140 (two lines).")
            if s.get("title_focus") and s["title_focus"] not in s.get("title", ""):
                problems.append(f"Slide {i}: title_focus is not a phrase from the title.")
            if not s.get("source"):
                problems.append(f"Slide {i} has no source line.")
        if s.get("type") == "decision" and not s.get("deadline", {}).get("text"):
            problems.append(f"Slide {i}: a decision needs a deadline block saying what happens with no decision.")
        if s.get("type") not in ("cover",) + tuple(ARCHETYPES):
            problems.append(f"Slide {i}: unknown type '{s.get('type')}'.")
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("out"); ap.add_argument("--profile")
    ap.add_argument("--skip-checks", action="store_true")
    a = ap.parse_args()
    spec = json.load(open(a.spec, encoding="utf-8"))
    problems = check_spec(spec)
    if problems and not a.skip_checks:
        print("Spec problems:\n- " + "\n- ".join(problems)); sys.exit(2)
    profile = json.load(open(a.profile, encoding="utf-8")) if a.profile else None
    theme = merge_theme(profile)
    set_font_widths(theme)
    meta = dict(spec.get("meta", {}))
    if profile and profile.get("classification") and not meta.get("classification"):
        meta["classification"] = profile["classification"]
    if profile and profile.get("template", {}).get("file"):
        frame = CompanyFrame(theme, meta, profile, os.path.dirname(os.path.abspath(a.profile)))
    else:
        frame = DefaultFrame(theme, meta)
    for page, s in enumerate(spec["slides"], 1):
        if s["type"] == "cover":
            frame.cover(s)
        else:
            ARCHETYPES[s["type"]](frame.content(s, page), s)
    frame.save(a.out)
    print(f"Wrote {a.out}: {len(spec['slides'])} slides, " + ("company template" if isinstance(frame, CompanyFrame) else "default look"))


if __name__ == "__main__":
    main()
