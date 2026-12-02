#!/usr/bin/env python3
"""Package every Metro Mint variant as a Cinnamon Spices theme.

usage: spice.py SPICES_REPO [--screenshots DIR]

Writes SPICES_REPO/<Name>/{info.json, README.md, icon.png, screenshot.png,
files/<Name>/...} for all 20 variants. Screenshots are taken from
DIR/<Name>.png (1280x800) when given; an existing screenshot is kept otherwise.
"""
import argparse, json, shutil, tempfile
from pathlib import Path
from PIL import Image, ImageDraw

import build

AUTHOR = "PhillipMwaniki"
ACCENT_NAMES = {"": "Mint green"}


def variants():
    for accent in build.ACCENTS:
        for dark in (True, False):
            name = "Metro-Mint" + ("-Dark" if dark else "") + (f"-{accent}" if accent else "")
            yield name, accent, dark


def icon(path, p):
    """128px tile-grid icon in the variant's accent."""
    acc, on = build.rgb(p["accent"]), build.rgb(p["on_accent"])
    im = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([8, 8, 119, 119], fill=acc)
    d.rectangle([24, 24, 103, 59], fill=on)
    d.rectangle([24, 68, 59, 103], fill=on)
    d.rectangle([68, 68, 103, 103], outline=on, width=6)
    im.save(path)


def readme(name, accent, dark, p):
    colour = ACCENT_NAMES.get(accent, accent)
    others = [n for n, *_ in variants() if n != name]
    return f"""# {name}

A flat, square, **Metro-style** theme for Cinnamon in the **Linux Mint colour
palette**. This is the **{'dark' if dark else 'light'}** version with the
**{colour}** accent (`{p['accent']}`). It includes matching GTK 2/3/4,
libadwaita and window-border (Metacity) themes, and is based on Mint-Y.

![screenshot](screenshot.png)

## Features

**Overall**
- Square corners everywhere. Only radio buttons and spinners stay round
- No text or icon shadows, gradients or bevels: flat surfaces and solid accent fills
- Light-weight headings for window titles, dialogs and the calendar
- Mint red `#F04A50` for close and delete actions, Mint orange `#F27835` for
  apps needing attention and the volume boost range

**Cinnamon desktop**
- Flat panel, with a full-width accent bar under running apps
- Main menu with an accent-coloured sidebar strip, square tiles for
  lock/log out/shut down (shut down in Mint red) and an accent-filled
  highlighted app
- Square pop-up menus with accent-filled hover and no drop shadows
- Notifications as flat cards with a thick accent edge
- Flat volume/brightness and workspace pop-ups with an accent level bar
- Alt-Tab with an accent outline on the selected window
- Today shown as a solid accent square in the calendar
- Dialogs with a heavy accent bar across the top
- Square tooltips, scrollbars, slider handles, desklets and workspace switcher

**Applications (GTK)**
- Flat buttons with 2px borders. Main actions are filled with the accent,
  delete actions with Mint red
- Text boxes whose border turns accent-coloured when clicked into
- Square checkboxes and Windows 8-style rectangular on/off switches
- Rectangular slider thumbs and square progress bars
- Tabs with an accent line under the current tab
- Selected rows in lists and sidebars filled with solid accent
- Wide, flat window buttons; close turns Mint red on hover

**Window borders**
- Square in every state (normal, maximised, tiled)
- Wide, full-height window buttons; close becomes a Mint-red block on hover

## Other variants

Metro Mint comes in all ten Mint accents, each in light and dark. They are all
available here in Spices:

{chr(10).join('- ' + o for o in others)}

## Tips

- Set *Window borders*, *Applications* and *Desktop* to the same variant in
  **System Settings → Themes**.
- Extensions that round window corners will undo the square window look.

## Licence

GPL-3.0-or-later. Based on Mint-Y by Linux Mint.
"""


def package(repo, shots):
    tmp = Path(tempfile.mkdtemp())
    for name, accent, dark in variants():
        theme = build.build(accent, dark, tmp)
        p = build.palette(build.SYS / ("Mint-Y" + ("-Dark" if dark else "") + (f"-{accent}" if accent else "")), dark)
        spice = repo / name
        if (spice / "files").exists():
            shutil.rmtree(spice / "files")
        (spice / "files").mkdir(parents=True)
        shutil.copytree(theme, spice / "files" / name)
        (spice / "info.json").write_text(json.dumps({
            "author": AUTHOR,
            "name": name,
            "description": (f"Flat, square Metro-style theme in the Linux Mint palette — "
                            f"{'dark' if dark else 'light'}, {ACCENT_NAMES.get(accent, accent)} accent. "
                            "Accent start-strip menu, tile-style notifications and OSDs, "
                            "square checkboxes and toggles. Includes GTK 2/3/4 and window borders. "
                            "Based on Mint-Y."),
            "license": "GPL-3.0-or-later",
        }, indent=4, ensure_ascii=False) + "\n")
        (spice / "README.md").write_text(readme(name, accent, dark, p))
        icon(spice / "icon.png", p)
        if shots and (shots / f"{name}.png").exists():
            shutil.copy(shots / f"{name}.png", spice / "screenshot.png")
        print(spice)
    shutil.rmtree(tmp)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("--screenshots")
    a = ap.parse_args()
    package(Path(a.repo).expanduser(), Path(a.screenshots).expanduser() if a.screenshots else None)
