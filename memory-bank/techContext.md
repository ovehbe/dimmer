# Tech Context — Dimmer

## Technologies
- **Language:** Python 3
- **GUI:** tkinter (Python standard library)
- **Config format:** JSON (`~/.dimmer.json`)

## Dependencies
None beyond the Python standard library. Requires `tkinter` to be installed (ships with most Python distributions; on some Linux distros it must be installed separately, e.g. `sudo apt install python3-tk`).

## Running
```bash
python3 dimmer.py
```

## Technical Constraints
- tkinter's `-alpha` attribute controls the entire window's transparency, including the slider widget itself — there is no way to make only the background transparent while keeping controls fully opaque with this approach.
- On Wayland (Linux), `-topmost` and `-alpha` behaviour may vary by compositor.
