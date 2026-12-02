# Metro Mint

A flat, square, Metro-style theme for **Linux Mint Cinnamon**, using
**Linux Mint's own colours**. It covers the Cinnamon desktop (panel, menu,
notifications, pop-ups), GTK 2/3/4 apps and window borders, in light and dark,
for all ten Mint accent colours. (GTK 2 apps keep the plain Mint-Y look.)

The theme is generated from Mint-Y, the theme that ships with Linux Mint. It
keeps Mint's colours and layout but changes the shapes to the Metro style.

![Dark widgets](screenshots/widgets-dark.png)

---

## Contents

- [Variants](#variants)
- [Features](#features)
  - [Overall style](#overall-style)
  - [Apps (GTK)](#apps-gtk)
  - [Window borders](#window-borders)
  - [Cinnamon desktop](#cinnamon-desktop)
- [Installing](#installing)
- [Applying a variant](#applying-a-variant)
- [How it is built](#how-it-is-built)
- [Customising](#customising)
- [Known limitations](#known-limitations)
- [Licence](#licence)

---

## Variants

Each accent comes in a **dark** and a **light** version, which makes 20 themes:

| Accent | Colour | Dark | Light |
|---|---|---|---|
| Mint (default) | `#35A854` | `Metro-Mint-Dark` | `Metro-Mint` |
| Aqua | `#1F9EDE` | `Metro-Mint-Dark-Aqua` | `Metro-Mint-Aqua` |
| Blue | `#0C75DE` | `Metro-Mint-Dark-Blue` | `Metro-Mint-Blue` |
| Grey | `#70737A` | `Metro-Mint-Dark-Grey` | `Metro-Mint-Grey` |
| Orange | `#FF7139` | `Metro-Mint-Dark-Orange` | `Metro-Mint-Orange` |
| Pink | `#E54980` | `Metro-Mint-Dark-Pink` | `Metro-Mint-Pink` |
| Purple | `#8C5DD9` | `Metro-Mint-Dark-Purple` | `Metro-Mint-Purple` |
| Red | `#E82127` | `Metro-Mint-Dark-Red` | `Metro-Mint-Red` |
| Sand | `#C5A07C` | `Metro-Mint-Dark-Sand` | `Metro-Mint-Sand` |
| Teal | `#199CA8` | `Metro-Mint-Dark-Teal` | `Metro-Mint-Teal` |

Every variant also uses these Mint colours:

- **Mint red** `#F04A50`: close-button hover, delete actions, shutdown button
- **Mint orange** `#F27835`: apps that need attention, volume boost above 100%

Text on the accent colour is **white**. The exception is an accent too light
for white text to be readable (currently only **Sand**), which gets
**dark text** instead. The build works this out from the colour's contrast.

| Light | Dark Sand (dark text on accent) |
|---|---|
| ![Light](screenshots/widgets-light.png) | ![Sand](screenshots/widgets-sand.png) |

---

## Features

### Overall style

- **Square corners everywhere.** Buttons, text boxes, menus, pop-ups,
  tooltips, scrollbars, progress bars, notifications, dialogs and user
  pictures. Only **radio buttons** and **loading spinners** stay round, as in
  Metro.
- **No raised or embossed look.** Text and icon shadows are removed, and
  buttons have no gradients or bevels.
- **Solid colour for state.** Selected, active and hovered items are filled
  with the accent colour instead of shaded.
- **Light-weight headings.** Window titles, dialog headlines, the calendar
  date and the menu's selected-app title use a thin font weight, as in
  Metro.

### Apps (GTK)

| Element | Metro Mint look |
|---|---|
| Buttons | Flat with a 2px border. The border brightens on hover, and the button fills with the accent when pressed or toggled |
| Main-action buttons (e.g. *Save*) | Solid accent fill, including in header bars |
| Delete buttons | Solid Mint red |
| Text boxes and number fields | 2px border that turns accent-coloured when you click into them |
| Checkboxes | Square boxes, accent-filled when checked |
| Radio buttons | Round, as in Metro |
| On/off switches | Windows 8 style: a framed rectangle with a solid block thumb, filled with the accent when on |
| Sliders | Thin square track with a rectangular thumb that turns accent-coloured on hover or drag |
| Progress and level bars | Square, accent fill |
| Tabs | Light-weight labels, with a 3px accent line under the current tab. The line follows the tab position (top, bottom, left, right) |
| Lists, tables, icon grids | Selected rows filled with solid accent. Sidebar rows (e.g. Files' places) also get an inner edge marker |
| Right-click menus and pop-ups | Square, 1px border, no drop shadow. The hovered item is filled with the accent |
| Header bars | Flat, no shadow, light-weight title |
| Window buttons in apps that draw their own title bar | Wide, flat rectangles. Close turns **Mint red** on hover, minimise and maximise turn grey on hover, and all three fill with the accent when pressed |
| Tooltips | Square, no shadow |

The GTK 3, GTK 4 and libadwaita stylesheets are squared and restyled. GTK 2 apps (rare
today) get Mint-Y's GTK 2 theme unchanged.

### Window borders

For apps that use Cinnamon's normal window borders (Metacity theme):

- Square corners in every state: normal, maximised, tiled, utility and attached
  dialogs
- No highlight line along the top edge
- **Wide 44px buttons** that fill the full height of the title bar
- **Close** is a plain icon normally. It becomes a **solid Mint-red block** on
  hover and a darker red when pressed
- Minimise and maximise show a flat filled rectangle on hover and when pressed

![Window frame](screenshots/window-frame.png)

### Cinnamon desktop

**Panel**
- Solid, flat background with a 1px edge line and no shadow
- Regular-weight text instead of bold
- **Window list:** each open app gets a full-width 3px **accent bar** under
  it. The active app gets a lighter background, apps needing attention turn
  **Mint orange**, and download/progress overlays use the accent
- Grouped window list badges and hover previews are square, and the selected
  preview gets a 2px accent border
- Workspace switcher: square buttons, with the current workspace filled with
  the accent

**Main menu**
- The **left sidebar** (user, places, favourites, lock/log out/shut down) is a
  solid **accent-coloured strip**, like the Windows 8 Start screen
- Sidebar items hover with a see-through panel and a 2px outline, tile-style
- Lock and log-out buttons are square tiles. **Shut down** is a solid
  Mint-red tile
- The highlighted app in the list is filled with the accent. The current
  category gets a 4px accent edge on its left
- Newly installed apps are shown in the accent colour instead of bold
- Search box: square with a 2px border that turns accent-coloured on focus

![Menu](screenshots/menu.png)

**Pop-up menus** (applet menus, right-click menus)
- Square, with a 1px border and no drop shadow
- Hovered items are filled with the accent and white (or dark) text

**Notifications**
- Flat, square cards with a **thick 6px accent edge** on the left
- Larger, regular-weight titles
- Square action buttons

![Notification](screenshots/notification.png)

**On-screen pop-ups and switchers**
- Volume/brightness, workspace and info pop-ups: flat dark panels with no
  rounding. The **level bar is accent-coloured**, and the boost range above
  100% is Mint orange
- **Alt-Tab:** flat dark panel. The selected window gets a 2px accent outline
  and an accent tint
- **Window tiling preview:** accent outline with a see-through accent fill
- **Expo (workspace overview):** square thumbnails, with the active workspace
  outlined by a 4px accent border

**Calendar**
- Today is a **solid accent square**
- Big, thin header showing today's date, and a light-weight month title

**Dialogs** (run dialog, password prompts, log-out confirmations)
- Square, with a **4px accent bar across the top**
- Large, light-weight headlines
- The default button is solid accent, the destructive button solid Mint red,
  and other buttons have a 2px border

**Everything else**
- Tooltips: square and bordered
- Sliders in applets (e.g. volume): square handle, accent fill
- Scrollbars: thin square handles that turn accent-coloured on hover
- Desklets and the media player: square

---

## Installing

Requirements:

- Linux Mint with Cinnamon (built and tested on Mint 22.3 / Cinnamon 6.6)
- The Mint-Y themes installed in `/usr/share/themes` (they come with Mint)
- Python 3 with Pillow (`sudo apt install python3-pil`)

```sh
git clone https://github.com/PhillipMwaniki/metro-mint-theme.git
cd metro-mint-theme

python3 build.py            # Metro-Mint + Metro-Mint-Dark only
python3 build.py --all      # all 20 variants
python3 build.py --all --dest /some/dir   # build somewhere other than ~/.themes
```

Themes are written to `~/.themes`. Running the build again replaces the
existing Metro Mint folders.

## Applying a variant

**System Settings → Themes**, then set *Window borders*, *Applications* and
*Desktop* to the same Metro Mint variant.

Or from a terminal:

```sh
T=Metro-Mint-Dark-Blue
gsettings set org.cinnamon.desktop.interface   gtk-theme "$T"   # apps
gsettings set org.cinnamon.desktop.wm.preferences theme "$T"     # window borders
gsettings set org.cinnamon.theme name "$T"                       # desktop
```

The desktop and window-border changes apply straight away. Open apps pick up
the new GTK theme straight away too, or the next time they start.

---

## How it is built

`build.py` makes each variant from the matching Mint-Y theme:

1. **Copy** `Mint-Y[-Dark][-Accent]` from `/usr/share/themes`.
2. **Read the accent colour** from Mint-Y's `theme_selected_bg_color`, and
   choose white or dark text for it based on contrast.
3. **Square every stylesheet:** set every `border-radius`,
   `-gtk-outline-radius` and `-slider-handle-radius` to 0, except for rules
   that style radio buttons, circular buttons, spinners or dots.
4. **Flatten:** set every `text-shadow` and `-gtk-icon-shadow` to `none`.
5. **Add the Metro rules:** fill in `src/gtk-metro.css` and
   `src/cinnamon-metro.css` with the variant's colours, and append them to
   the GTK 3/4 and Cinnamon stylesheets. Mint-Y's selected-text colour
   settings are set to the chosen text colour too.
6. **Redraw images:** fill in the rounded corners of every checkbox image, and
   redraw every on/off switch image as a rectangular Windows 8-style toggle.
7. **Window borders:** take Mint-Y's Metacity theme, turn off rounded
   corners, swap the circular button backgrounds for full-height rectangles,
   remove the top highlight, widen the buttons and make close Mint red.
8. Write `index.theme` and copy in the GPL licence.

```
metro-mint-theme/
├── build.py                 # the generator
├── src/
│   ├── gtk-metro.css        # GTK 3/4 Metro rules (template)
│   └── cinnamon-metro.css   # Cinnamon desktop Metro rules (template)
├── screenshots/
├── COPYING                  # GPL-3.0
└── README.md
```

## Customising

The two CSS files in `src/` are templates. Write `{name}` for a colour, or
`{name/0.5}` for the same colour as `rgba()` with that opacity. Available
names:

| Name | Meaning |
|---|---|
| `accent`, `on_accent` | Accent colour and the text colour used on it |
| `red`, `red_dark`, `orange` | Mint red, darker Mint red, Mint orange |
| `panel`, `panel_edge` | Panel background and its edge line |
| `surface`, `surface2` | Menu/pop-up backgrounds (base and raised) |
| `hover`, `border`, `field`, `track`, `btn_border` | Hover fill, borders, text-box fill, slider track, button border |
| `fg`, `fg_dim` | Main and dimmed text |
| `osd` | Background of the on-screen pop-ups and Alt-Tab |

The dark and light values for these are the `DARK` and `LIGHT` dictionaries at
the top of `build.py`. Edit them, run `python3 build.py --all` again, then
reapply the theme. To reload only the desktop styles without changing theme,
run `Main.loadTheme()` in Looking Glass (`Alt+F2` → `lg`).

## Known limitations

- **Some apps don't follow the theme.** libadwaita (GNOME) apps read
  `~/.config/gtk-4.0`, so they only follow Metro Mint if that folder points
  at the theme's `gtk-4.0` files. Electron, Qt and Firefox/Chromium apps use
  their own styling.
- **Window-rounding extensions** (e.g. RoundedCorners) will round windows
  again. Turn them off for square windows.
- **The Red accent** is very close to Mint red, so in the Red variants the
  close-button hover and delete buttons stand out less.
- The theme is a **derivative of the installed Mint-Y**. If a Mint update
  changes Mint-Y, run the build again.

## Licence

GPL-3.0-or-later, as a derivative of Mint-Y by Linux Mint. See `COPYING`.
Not affiliated with Linux Mint or Microsoft. "Metro" refers to the general
design style.
