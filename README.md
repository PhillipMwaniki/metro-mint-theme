# Metro Mint

A Metro-style (flat, square, tile-like) Cinnamon / GTK / Metacity theme in the
Linux Mint colour palette. It is generated from Mint-Y, so it keeps Mint's own
colours: Mint green `#35A854` by default, Mint red `#F04A50`, Mint orange
`#F27835`, and every Mint-Y accent as an optional variant.

What changes compared with Mint-Y:

- every corner squared (radios and spinners stay round), no text/icon shadows
- square checkboxes and Windows-8-style rectangular toggles
- 2px framed buttons and entries; entries turn accent on focus
- solid accent selection in lists, menus and popovers
- pivot-style notebook tabs with an accent rule; light-weight header titles
- wide flat caption buttons, close turns Mint red (CSD and Metacity frames)
- Cinnamon: flat panel with accent running bars, menu sidebar as an accent
  "start strip", toasts with a thick accent edge, square OSDs/alt-tab/calendar

## Build

    python3 build.py            # Metro-Mint + Metro-Mint-Dark into ~/.themes
    python3 build.py --all      # plus Aqua, Blue, Grey, Orange, Pink, Purple, Red, Sand, Teal
    python3 build.py --dest DIR

Needs Mint-Y installed (`/usr/share/themes/Mint-Y*`) and Pillow.

## Apply

    gsettings set org.cinnamon.theme name Metro-Mint-Dark
    gsettings set org.cinnamon.desktop.interface gtk-theme Metro-Mint-Dark
    gsettings set org.cinnamon.desktop.wm.preferences theme Metro-Mint-Dark

Licence: GPL-3.0-or-later (Mint-Y derivative).
