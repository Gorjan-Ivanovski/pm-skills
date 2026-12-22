#!/usr/bin/env python3
"""Render a deck to PNG pages and a contact sheet so it can be looked at before it is sent.

Usage: python render_check.py deck.pptx [out_dir]

Needs LibreOffice (soffice) and pdftoppm. Prints the PNG paths. If neither tool is
available it says so and exits 3; the deck itself is unaffected.
"""
import glob, os, shutil, subprocess, sys

def find_soffice():
    wrappers = glob.glob("/mnt/skills/public/pptx/scripts/office/soffice.py")
    if wrappers:
        return [sys.executable, wrappers[0]]
    for name in ("soffice", "libreoffice"):
        p = shutil.which(name)
        if p:
            return [p]
    mac = "/Applications/LibreOffice.app/Contents/MacOS/soffice"
    return [mac] if os.path.exists(mac) else None

def main():
    deck = os.path.abspath(sys.argv[1])
    out = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.splitext(deck)[0] + "-check"
    os.makedirs(out, exist_ok=True)
    so = find_soffice()
    if not so or not shutil.which("pdftoppm"):
        print("Cannot render here: LibreOffice or pdftoppm is missing. Open the deck in PowerPoint to check it.")
        sys.exit(3)
    subprocess.run(so + ["--headless", "--convert-to", "pdf", "--outdir", out, deck], check=True, timeout=240,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    pdf = os.path.join(out, os.path.splitext(os.path.basename(deck))[0] + ".pdf")
    subprocess.run(["pdftoppm", "-r", "80", "-png", pdf, os.path.join(out, "slide")], check=True)
    pages = sorted(glob.glob(os.path.join(out, "slide-*.png")))
    try:
        from PIL import Image
        ims = [Image.open(p) for p in pages]
        w, h = ims[0].size
        cols = 2
        for n in range(0, len(ims), 6):
            chunk = ims[n:n + 6]
            rows = (len(chunk) + 1) // cols
            sheet = Image.new("RGB", (cols * w + 12, rows * h + 12 * (rows - 1)), "#777777")
            for i, im in enumerate(chunk):
                sheet.paste(im, ((i % cols) * (w + 12), (i // cols) * (h + 12)))
            name = os.path.join(out, f"sheet-{n // 6 + 1}.png")
            sheet.save(name)
            print(name)
    except ImportError:
        for p in pages:
            print(p)
    print(f"{len(pages)} slides rendered. Fonts may be substituted here; judge layout, not typeface.")

if __name__ == "__main__":
    main()
