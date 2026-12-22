#!/usr/bin/env python3
"""Read a company's templates and write a draft profile.json for it.

Usage:
    python extract_template.py "<profiles folder>/<Company>"

Looks in that folder (and its templates/ subfolder) for .pptx, .potx, .docx and .dotx
files. Reads the theme colours, theme fonts, slide size and layouts, proposes how the
company's colours map to the report's colour roles, checks contrast, and writes
profile.json with "confirmed": false. It never changes the template files.

Brand guideline PDFs and images are not parsed here: read them yourself and edit
profile.json by hand (see references/company-profiles.md).
"""
import glob, json, os, re, sys, zipfile
from xml.etree import ElementTree as ET

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"

DEFAULTS = {"ink": "1A2433", "primary": "1F3A5F", "accent": "2563EB", "muted": "5B6775", "panel": "F3F5F8",
            "rule": "D5DAE1", "data": "A7B0BB", "paper": "FFFFFF", "on_dark": "FFFFFF", "on_dark_muted": "C9D6E8",
            "on": "15803D", "risk": "D97706", "off": "B91C1C"}


def lum(h):
    def ch(v):
        v /= 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def mix(a, b, t):
    return "".join("%02X" % round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (0, 2, 4))


def darken_until(h, bg, target):
    out, t = h, 0.0
    while contrast(out, bg) < target and t < 1:
        t += 0.05
        out = mix(h, "000000", t)
    return out


def saturation(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    mx, mn = max(r, g, b), min(r, g, b)
    return 0 if mx == 0 else (mx - mn) / mx


def read_theme(z, path):
    root = ET.fromstring(z.read(path))
    colours, fonts = {}, {}
    scheme = root.find(f".//{A}clrScheme")
    if scheme is not None:
        for el in scheme:
            name = el.tag.replace(A, "")
            c = el.find(f"{A}srgbClr")
            if c is not None:
                colours[name] = c.get("val").upper()
            else:
                c = el.find(f"{A}sysClr")
                if c is not None:
                    colours[name] = (c.get("lastClr") or "000000").upper()
    fs = root.find(f".//{A}fontScheme")
    if fs is not None:
        for kind, key in (("majorFont", "heading"), ("minorFont", "body")):
            lat = fs.find(f"{A}{kind}/{A}latin")
            if lat is not None and lat.get("typeface"):
                fonts[key] = lat.get("typeface")
    return colours, fonts


def read_pptx(path):
    info = {"file": os.path.basename(path), "layouts": []}
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        themes = sorted(n for n in names if re.match(r"ppt/theme/theme\d+\.xml$", n))
        if themes:
            info["theme_colours"], info["theme_fonts"] = read_theme(z, themes[0])
        pres = ET.fromstring(z.read("ppt/presentation.xml"))
        sz = pres.find(f"{P}sldSz")
        if sz is not None:
            info["slide_size_in"] = [round(int(sz.get("cx")) / 914400, 2), round(int(sz.get("cy")) / 914400, 2)]
        for n in sorted((n for n in names if re.match(r"ppt/slideLayouts/slideLayout\d+\.xml$", n)),
                        key=lambda s: int(re.findall(r"\d+", s)[-1])):
            root = ET.fromstring(z.read(n))
            csld = root.find(f"{P}cSld")
            phs = [ph.get("type", "body") for ph in root.iter(f"{P}ph")]
            info["layouts"].append({"name": csld.get("name") if csld is not None else n, "placeholders": phs})
        info["sample_slides"] = len([n for n in names if re.match(r"ppt/slides/slide\d+\.xml$", n)])
    return info


def read_docx(path):
    info = {"file": os.path.basename(path)}
    with zipfile.ZipFile(path) as z:
        themes = [n for n in z.namelist() if re.match(r"word/theme/theme\d+\.xml$", n)]
        if themes:
            info["theme_colours"], info["theme_fonts"] = read_theme(z, themes[0])
    return info


def propose(theme_colours):
    """Map theme colours to report roles. Every choice is explained in notes."""
    c, notes = dict(DEFAULTS), []
    tc = theme_colours or {}
    paper = "FFFFFF"
    lt1 = tc.get("lt1", "FFFFFF")
    if lum(lt1) > 0.85:
        paper = lt1
    c["paper"] = paper
    dk1, dk2 = tc.get("dk1"), tc.get("dk2")
    if dk1 and contrast(dk1, paper) >= 7:
        c["ink"] = dk1
    accents = [tc[k] for k in ("accent1", "accent2", "accent3", "accent4", "accent5", "accent6") if k in tc]
    dark_pool = [x for x in ([dk2] if dk2 else []) + accents if x and contrast(x, "FFFFFF") >= 7 and saturation(x) > 0.15]
    if dark_pool:
        c["primary"] = dark_pool[0]
    elif accents:
        c["primary"] = darken_until(accents[0], "FFFFFF", 7)
        notes.append(f"No theme colour is dark enough for bands with white text, so primary is accent1 darkened to {c['primary']}.")
    else:
        notes.append("The template has no usable theme colours; default colours are kept.")
    pick = None
    for x in accents:
        if x != c["primary"] and saturation(x) > 0.3 and contrast(x, c["primary"]) >= 1.5:
            pick = x
            break
    if pick:
        if contrast(pick, paper) < 4.5:
            adj = darken_until(pick, paper, 4.5)
            notes.append(f"Accent {pick} is too light for text on the page background ({contrast(pick, paper):.1f}:1), "
                         f"so the focus colour is darkened to {adj}. The original stays available for fills.")
            pick = adj
        c["accent"] = pick
    elif accents:
        c["accent"] = darken_until(accents[0], paper, 4.5)
    c["accent_tint"] = mix(c["accent"], paper, 0.88)
    import colorsys
    def hue(h):
        r, g, bl = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
        return colorsys.rgb_to_hsv(r, g, bl)[0] * 360
    for key, word in (("on", "On track green"), ("risk", "At risk amber"), ("off", "Off track red")):
        d = abs(hue(c["accent"]) - hue(c[key]))
        if min(d, 360 - d) < 25 and saturation(c["accent"]) > 0.3:
            notes.append(f"The focus colour {c['accent']} is close to the {word}, so a highlight could be read as a "
                         "status. Prefer another brand colour for 'accent' if the palette has one.")
    lt2 = tc.get("lt2")
    if lt2 and 0.75 < lum(lt2) < 0.97 and saturation(lt2) < 0.25:
        c["panel"] = lt2
    c["on_dark"] = "FFFFFF"
    c["on_dark_muted"] = mix(c["primary"], "FFFFFF", 0.75)
    notes.append("Status colours (on, risk, off) are the report defaults, not brand colours. Change them only if the "
                 "company has its own status palette, and keep the shapes and words either way.")
    return c, notes


def contrast_report(c):
    rows = []
    def add(label, fg, bg, need):
        r = contrast(c[fg], c[bg])
        rows.append({"pair": label, "ratio": round(r, 1), "needs": need, "pass": r >= need})
    add("body text on page", "ink", "paper", 4.5)
    add("focus phrase on page", "accent", "paper", 4.5)
    add("muted text on page", "muted", "paper", 4.5)
    add("body text on panel", "ink", "panel", 4.5)
    add("text on dark band", "on_dark", "primary", 4.5)
    add("text on focus fill", "on_dark", "accent", 4.5)
    add("body text on focus tint", "ink", "accent_tint", 4.5)
    for k in ("on", "risk", "off"):
        add(f"status mark '{k}' on page", k, "paper", 3.0)
    return rows


def main():
    folder = os.path.abspath(sys.argv[1])
    company = os.path.basename(folder.rstrip("/"))
    files = []
    for sub in ("", "templates"):
        for ext in ("pptx", "potx", "docx", "dotx", "pdf", "png", "jpg", "jpeg", "svg"):
            files += glob.glob(os.path.join(folder, sub, f"*.{ext}"))
    files = [f for f in files if not os.path.basename(f).startswith("~$")]
    decks = [f for f in files if f.lower().endswith((".pptx", ".potx"))]
    docs = [f for f in files if f.lower().endswith((".docx", ".dotx"))]
    other = [f for f in files if f.lower().endswith((".pdf", ".png", ".jpg", ".jpeg", ".svg"))]
    found = {"powerpoint": [read_pptx(f) for f in decks], "word": [read_docx(f) for f in docs],
             "to_read_by_hand": [os.path.relpath(f, folder) for f in other]}
    profile = {"company": company, "confirmed": False, "classification": "", "template": {}, "notes": []}
    theme_colours, fonts = {}, {}
    if decks:
        # prefer a real template with layouts; .potx first, then the deck with the most layouts
        ranked = sorted(zip(decks, found["powerpoint"]),
                        key=lambda x: (not x[0].lower().endswith(".potx"), -len(x[1]["layouts"])))
        path, info = ranked[0]
        theme_colours, fonts = info.get("theme_colours", {}), info.get("theme_fonts", {})
        names = [l["name"] for l in info["layouts"]]
        cover = next((l["name"] for l in info["layouts"] if "ctrTitle" in l["placeholders"]), names[0] if names else "")
        cands = [l for l in info["layouts"] if "title" in l["placeholders"]]
        cands.sort(key=lambda l: len([p for p in l["placeholders"] if p in ("body", "pic", "chart", "tbl", "obj")]))
        content = next((l["name"] for l in info["layouts"] if l["name"].strip().lower() == "title only"),
                       cands[0]["name"] if cands else (names[-1] if names else ""))
        profile["template"] = {"file": os.path.relpath(path, folder), "layouts": {"cover": cover, "content": content},
                               "slide_size_in": info.get("slide_size_in"), "all_layouts": names}
        if len(decks) > 1:
            profile["notes"].append(f"Several PowerPoint files were found; '{os.path.basename(path)}' was chosen. "
                                    "Change template.file if another one is the real template.")
        if info.get("slide_size_in") and abs(info["slide_size_in"][0] / info["slide_size_in"][1] - 16 / 9) > 0.05:
            profile["notes"].append(f"The template is {info['slide_size_in'][0]} x {info['slide_size_in'][1]} in, not 16:9. "
                                    "Content is scaled to fit and will be smaller; check the proof.")
    elif docs:
        theme_colours = found["word"][0].get("theme_colours", {})
        fonts = found["word"][0].get("theme_fonts", {})
        profile["notes"].append("No PowerPoint template was found, so packs use the default layout with this company's "
                                "colours and fonts.")
    else:
        profile["notes"].append("No Office template was found. Fill in colours and fonts from the brand guidelines by hand.")
    colours, notes = propose(theme_colours)
    profile["colors"] = colours
    profile["fonts"] = {"heading": fonts.get("heading", "Georgia"), "body": fonts.get("body", "Arial")}
    profile["notes"] += notes
    if other:
        profile["notes"].append("Brand files not yet read: " + ", ".join(found["to_read_by_hand"]) +
                                ". Read them and correct colours, fonts, logo rules and tone of voice in this profile.")
    profile["contrast"] = contrast_report(colours)
    fails = [r["pair"] for r in profile["contrast"] if not r["pass"]]
    if fails:
        profile["notes"].append("Contrast fails for: " + "; ".join(fails) + ". Adjust those colours before use.")
    profile["voice"] = {"spelling": "Australian English", "rules": []}
    profile["found"] = found
    out = os.path.join(folder, "profile.json")
    if os.path.exists(out):
        old = json.load(open(out, encoding="utf-8"))
        if old.get("confirmed"):
            out = os.path.join(folder, "profile.draft.json")
            print("A confirmed profile already exists; the new reading is written beside it for comparison.")
    json.dump(profile, open(out, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print(f"Wrote {out}")
    print(json.dumps({k: profile[k] for k in ("template", "colors", "fonts", "notes")}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
