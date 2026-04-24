# Progress — Dimmer

## What Works
- Black overlay window with adjustable opacity
- Horizontal slider (range 35–100%)
- Keyboard shortcuts (arrow keys ±3/±5, Escape to quit)
- Persistence of last-used alpha value in `~/.dimmer.json`
- Always-on-top behaviour

## What's Left to Build
- Nothing currently planned — baseline functionality is complete.

## Known Issues
- The slider widget itself becomes transparent along with the window (tkinter limitation).
- Slider minimum via keyboard (`bump`) allows going down to 25, while the slider widget minimum is 35 — minor inconsistency.
- No system-tray integration or global hotkey to toggle visibility.

## Current Status
**Functional** — single-file utility, ready to use.
