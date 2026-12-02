#!/usr/bin/env python3
"""Build the Metro Mint Cinnamon/GTK/Metacity themes from Linux Mint's Mint-Y.

Mint-Y already carries the Linux Mint palette (Mint green #35A854 plus the
Aqua/Blue/Orange/... accents, Mint red #F04A50, Mint orange #F27835). This
script keeps those colours and reshapes the theme into a Metro look:
square corners everywhere, no bevels or drop shadows, square checkboxes and
Windows-8-style rectangular toggles, wide flat caption buttons, and a
Cinnamon shell with an accent "start strip" in the menu.

usage: build.py [--all] [--dest DIR]
  default builds Metro-Mint and Metro-Mint-Dark (Mint green);
  --all also builds every Mint-Y accent (Metro-Mint-Dark-Aqua, ...).
"""
import argparse, re, shutil
from pathlib import Path
from PIL import Image, ImageDraw

SYS = Path("/usr/share/themes")
HERE = Path(__file__).resolve().parent
ACCENTS = ["", "Aqua", "Blue", "Grey", "Orange", "Pink", "Purple", "Red", "Sand", "Teal"]
MINT_RED, MINT_ORANGE = "#F04A50", "#F27835"

DARK = dict(panel="#1b1b1e", panel_edge="#2a2a2f", surface="#222226", surface2="#2b2b30",
            hover="#38383e", border="#3a3a41", field="#2e2e33", track="#45454c",
            fg="#e8e8e8", fg_dim="#9a9aa1", osd="#1b1b1e", btn_border="#45454c")
LIGHT = dict(panel="#f3f3f4", panel_edge="#dcdce0", surface="#fbfbfb", surface2="#ececee",
             hover="#dedee2", border="#cfcfd4", field="#ffffff", track="#c8c8cd",
             fg="#202022", fg_dim="#6a6a70", osd="#1b1b1e", btn_border="#c4c4c9")


# ---- colour helpers ----------------------------------------------------------
def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def hexs(c):
    return "#%02x%02x%02x" % tuple(c)


def luminance(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def darken(c, f):
    return tuple(round(v * f) for v in c)


def palette(src, dark):
    css = (src / "gtk-3.0/gtk.css").read_text()
    accent = re.search(r"@define-color theme_selected_bg_color (#[0-9a-fA-F]{6});", css).group(1)
    p = dict(DARK if dark else LIGHT)
    a = rgb(accent)
    # white text, as Mint-Y uses, unless the accent is too light for it (Sand)
    p["on_accent"] = "#ffffff" if (1.05 / (luminance(a) + 0.05)) >= 2.5 else "#1b1b1e"
    p.update(accent=accent, red=MINT_RED, red_dark=hexs(darken(rgb(MINT_RED), 0.8)), orange=MINT_ORANGE)
    return p


def fill(template, p):
    """{name} -> #hex, {name/0.5} -> rgba(r, g, b, 0.5)."""
    def sub(m):
        col = p[m.group(1)]
        return "rgba(%d, %d, %d, %s)" % (*rgb(col), m.group(2)) if m.group(2) else col
    return re.sub(r"\{([a-z_0-9]+)(?:/([\d.]+))?\}", sub, template)


# ---- CSS reshaping -----------------------------------------------------------
KEEP_ROUND = re.compile(r"radio|circular|spinner|\.dot\b", re.I)
RADIUS = re.compile(r"((?:-gtk-outline-|outline-|-slider-handle-)?(?:border-radius[-a-z]*|radius))\s*:\s*[^;}]+")


def square(css):
    """Zero every corner radius except on selectors that must stay round."""
    out = []
    for block in re.split(r"(?<=\})", css):
        if "{" in block:
            sel, body = block.split("{", 1)
            if not KEEP_ROUND.search(sel.split("}")[-1]):
                body = RADIUS.sub(lambda m: m.group(1) + ": 0", body)
            block = sel + "{" + body
        out.append(block)
    return "".join(out)


def flatten(css):
    """Drop text/icon shadows — Metro has no embossing."""
    css = re.sub(r"text-shadow\s*:\s*[^;}]+", "text-shadow: none", css)
    return re.sub(r"-gtk-icon-shadow\s*:\s*[^;}]+", "-gtk-icon-shadow: none", css)


# ---- image assets --------------------------------------------------------------
def square_checkbox(path):
    """Fill the rounded corners of a checkbox asset so it becomes a hard square."""
    im = Image.open(path).convert("RGBA")
    px = im.load()
    bbox = im.getchannel("A").point(lambda a: 255 if a > 20 else 0).getbbox()
    if not bbox:
        return
    x0, y0, x1, y1 = bbox[0], bbox[1], bbox[2] - 1, bbox[3] - 1
    mx, my = (x0 + x1) // 2, (y0 + y1) // 2
    r = max(2, (x1 - x0) // 4)
    for cx, cy, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        for i in range(r):
            for j in range(r):
                x, y = cx + sx * i, cy + sy * j
                # i = distance from vertical edge, j = from horizontal edge
                px[x, y] = px[x, my] if i <= j else px[mx, y]
    im.save(path)


def draw_switch(path, p, dark):
    """Windows-8 style toggle: framed rectangle, inner fill, solid block thumb."""
    name = path.stem.replace("@2", "")
    scale = 2 if "@2" in path.stem else 1
    w, h = 52 * scale, 24 * scale
    on = "active" in name
    insensitive = "insensitive" in name
    selected = "selected" in name
    fg = rgb(DARK["fg"] if "dark" in name else LIGHT["fg"])
    if selected:
        fg = (255, 255, 255)
    frame = fg
    fill_c = rgb(p["accent"]) if on else None
    if selected and on:
        fill_c = (255, 255, 255)
    alpha = 110 if insensitive else 255

    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    b = 2 * scale
    tw = 12 * scale  # thumb width
    d.rectangle([0, 0, w - 1, h - 1], outline=(*frame, alpha), width=b)
    if fill_c:
        g = 4 * scale
        d.rectangle([g, g, w - 1 - g - tw, h - 1 - g], fill=(*fill_c, alpha))
    thumb = (255, 255, 255) if selected and not on else fg
    if selected and on:
        thumb = rgb(p["accent"])
    tx = w - tw if on else 0
    d.rectangle([tx, 0, tx + tw - 1, h - 1], fill=(*thumb, alpha))
    im.save(path)


# ---- window manager (metacity) -------------------------------------------------
def metacity(dest, p, dark):
    wm = dest / "metacity-1"
    shutil.rmtree(wm, ignore_errors=True)
    shutil.copytree(SYS / "Mint-Y/metacity-1", wm)
    x = (wm / "metacity-theme-3.xml").read_text()
    x = x.replace("<name>Mint-Y</name>", f"<name>{dest.name}</name>")
    x = re.sub(r'rounded_(top|bottom)_(left|right)="\d+"', r'rounded_\1_\2="false"', x)
    # square borders instead of arcs, and no bevel highlight
    x = x.replace('draw_ops="rounded_border_focused"', 'draw_ops="border_focused"')
    x = x.replace('draw_ops="rounded_border_unfocused"', 'draw_ops="border_unfocused"')
    x = re.sub(r'(<draw_ops name="(?:rounded_)?hilight">).*?(</draw_ops>)', r"\1\2", x, flags=re.S)
    # wide caption buttons that fill the titlebar
    x = re.sub(r'(<distance name="button_width" value=")\d+', r"\g<1>44", x)
    x = re.sub(r'(<border name="title_border" left=")\d+(" right=")\d+', r"\g<1>12\g<2>0", x)
    x = re.sub(r'<image filename="button-bg.svg" colorize="([A-Za-z_]+)"[^>]*/>',
               r'<rectangle color="\1" x="0" y="0" width="width" height="height" filled="true"/>', x)
    # close: plain glyph at rest, Mint red block on hover/press
    x = re.sub(r'(<constant name="C_button_close_bg_focused" value=")[^"]+', r"\g<1>#000000", x)
    x = re.sub(r'(<constant name="C_button_close_bg_hover" value=")[^"]+', rf"\g<1>{p['red']}", x)
    x = re.sub(r'(<constant name="C_button_close_bg_active" value=")[^"]+', rf"\g<1>{p['red_dark']}", x)
    x = re.sub(r'(<constant name="C_icon_close_bg" value=")[^"]+', r"\g<1>#ffffff", x)
    x = re.sub(r'(<draw_ops name="close_focused">\s*)<rectangle[^>]*/>\s*<image([^>]*)colorize="C_icon_close_bg"',
               r'\1<image\2colorize="C_icon_bg_focused"', x)
    x = re.sub(r'(<draw_ops name="close_unfocused">\s*)<rectangle[^>]*/>\s*<image([^>]*)colorize="C_icon_close_bg"',
               r'\1<image\2colorize="C_icon_bg_unfocused"', x)
    (wm / "metacity-theme-3.xml").write_text(x)
    (wm / "thumbnail.png").unlink(missing_ok=True)


# ---- theme-chooser thumbnails -----------------------------------------------------
def thumbnails(dest, p):
    """Small previews shown in System Settings > Themes, drawn in the variant's colours."""
    acc, on = rgb(p["accent"]), rgb(p["on_accent"])
    fg, dim, bg = rgb(p["fg"]), rgb(p["fg_dim"]), rgb(p["surface"])

    # desktop: a panel with a Start tile and running apps underlined in the accent
    im = Image.new("RGB", (247, 60), rgb(p["panel"]))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 59, 59], fill=acc)
    d.rectangle([12, 12, 47, 27], fill=on)            # wide tile
    d.rectangle([12, 32, 27, 47], fill=on)            # two small tiles below
    d.rectangle([32, 32, 47, 47], outline=on, width=3)
    for i, c in enumerate((rgb(p["hover"]), rgb(p["surface2"]), rgb(p["surface2"]))):
        x = 72 + i * 58
        d.rectangle([x, 8, x + 49, 51], fill=c)
        d.rectangle([x + 13, 16, x + 36, 39], outline=fg, width=3)
        d.rectangle([x, 52, x + 49, 59], fill=acc if i < 2 else rgb(p["panel"]))
    im.save(dest / "cinnamon/thumbnail.png")

    # apps: a framed button, a checked square checkbox and an on switch
    im = Image.new("RGB", (120, 35), bg)
    d = ImageDraw.Draw(im)
    d.rectangle([5, 6, 64, 28], outline=rgb(p["btn_border"]), width=2)
    d.rectangle([20, 16, 49, 18], fill=fg)
    d.rectangle([71, 10, 84, 23], fill=acc)
    d.line([(74, 17), (77, 20), (82, 13)], fill=on, width=2)
    d.rectangle([90, 10, 115, 23], outline=fg, width=2)
    d.rectangle([93, 13, 107, 20], fill=acc)
    d.rectangle([109, 10, 115, 23], fill=fg)
    im.save(dest / "gtk-3.0/thumbnail.png")

    # window borders: flat title bar with wide buttons, close in Mint red
    im = Image.new("RGB", (100, 32), rgb(p["surface2"]))
    d = ImageDraw.Draw(im)
    d.rectangle([8, 13, 40, 17], fill=dim)
    d.rectangle([34, 0, 55, 31], fill=rgb(p["hover"]))
    d.line([(40, 16), (49, 16)], fill=fg, width=2)
    d.rectangle([62, 11, 71, 20], outline=fg, width=2)
    d.rectangle([78, 0, 99, 31], fill=rgb(p["red"]))
    d.line([(84, 11), (93, 20)], fill=(255, 255, 255), width=2)
    d.line([(84, 20), (93, 11)], fill=(255, 255, 255), width=2)
    im.save(dest / "metacity-1/thumbnail.png")


# ---- build -------------------------------------------------------------------------
def build(accent, dark, root):
    base = "Mint-Y" + ("-Dark" if dark else "") + (f"-{accent}" if accent else "")
    name = "Metro-Mint" + ("-Dark" if dark else "") + (f"-{accent}" if accent else "")
    src, dest = SYS / base, root / name
    p = palette(src, dark)
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(src, dest, ignore=shutil.ignore_patterns("xfwm4", "openbox-3", "thumbnail.png"))
    shutil.copy("/usr/share/common-licenses/GPL-3", dest / "COPYING")

    gtk_extra = fill((HERE / "src/gtk-metro.css").read_text(), p)
    for css in dest.rglob("*.css"):
        t = flatten(square(css.read_text()))
        if css.parent.name in ("gtk-3.0", "gtk-4.0") and css.name.startswith("gtk"):
            for var in ("theme_selected_fg_color", "selected_fg_color"):
                t = re.sub(rf"(@define-color {var}) [^;]+;", rf"\1 {p['on_accent']};", t)
            t = re.sub(r"(--accent-fg-color:\s*)[^;]+;", rf"\g<1>{p['on_accent']};", t)
            t += gtk_extra
        css.write_text(t)

    cin = dest / "cinnamon/cinnamon.css"
    cin.write_text(cin.read_text() + fill((HERE / "src/cinnamon-metro.css").read_text(), p))

    for png in dest.glob("gtk-*/assets/checkbox-*.png"):
        square_checkbox(png)
    for png in dest.glob("libadwaita-*/assets/checkbox-*.png"):
        square_checkbox(png)
    for png in dest.glob("gtk-*/assets/switch*.png"):
        draw_switch(png, p, dark)

    metacity(dest, p, dark)
    thumbnails(dest, p)
    (dest / "index.theme").write_text(
        f"[Desktop Entry]\nType=X-GNOME-Metatheme\nName={name}\n"
        f"Comment=Metro-style flat theme in the Linux Mint palette (from {base})\nEncoding=UTF-8\n\n"
        f"[X-GNOME-Metatheme]\nGtkTheme={name}\nMetacityTheme={name}\nIconTheme=Mint-Y\n"
        "ButtonLayout=:minimize,maximize,close\n")
    return dest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true", help="build every Mint accent")
    ap.add_argument("--dest", default="~/.themes")
    a = ap.parse_args()
    root = Path(a.dest).expanduser()
    root.mkdir(parents=True, exist_ok=True)
    for accent in (ACCENTS if a.all else [""]):
        for dark in (True, False):
            print(build(accent, dark, root))


if __name__ == "__main__":
    main()
