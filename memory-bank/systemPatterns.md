# System Patterns — Dimmer

## Architecture
Single-script application — no modules, no build step. Everything lives in `dimmer.py`.

## Key Patterns

### Configuration Persistence
- JSON file at `~/.dimmer.json` stores `{"alpha": <float>}`.
- `load_alpha()` reads on startup; `save_alpha()` writes on every slider change.
- Graceful fallback: any read/write error silently returns/uses the default (0.4).

### Window Setup
- tkinter root window with black background.
- `attributes("-topmost", True)` keeps it above all other windows.
- `attributes("-alpha", value)` controls whole-window transparency.

### Slider
- Range 35–100 (mapped to 0.35–1.0 alpha).
- `showvalue=False` — no numeric label displayed.
- Styled to blend with the dark overlay (black bg, white fg, dark trough).

### Keyboard Bindings
| Key | Action |
|-----|--------|
| Left / Right | ±3 on slider |
| Up / Down | ±5 on slider |
| Escape | Quit |

### Design Decisions
- No external dependencies — stdlib only (tkinter, json, os).
- Slider minimum is 35 (not 0) to prevent the window from becoming invisible and uncontrollable.
- `bump()` clamps to 25–100 range (keyboard can go slightly lower than the slider min).
