#!/usr/bin/env python3
"""
Tiny black-overlay dimmer.
- Window is black, a slider controls its opacity.
- Lower opacity = more see-through, higher = darker overlay.
- Remembers the last value in ~/.dimmer.json.
Run:  python3 dimmer.py      (Esc = quit)
"""
import json
import os
import tkinter as tk

CONFIG = os.path.expanduser("~/.dimmer.json")
DEFAULT_ALPHA = 0.4   # 0.0 = fully transparent, 1.0 = fully opaque


def load_alpha() -> float:
    try:
        with open(CONFIG) as f:
            return float(json.load(f).get("alpha", DEFAULT_ALPHA))
    except Exception:
        return DEFAULT_ALPHA


def save_alpha(a: float) -> None:
    try:
        with open(CONFIG, "w") as f:
            json.dump({"alpha": a}, f)
    except Exception:
        pass


root = tk.Tk()
root.title("Dimmer")
root.configure(bg="black")
root.attributes("-topmost", True)
root.geometry("480x300+200+200")

alpha = load_alpha()
root.attributes("-alpha", alpha)


def on_slide(v):
    a = float(v) / 100.0
    root.attributes("-alpha", a)
    save_alpha(a)


slider = tk.Scale(
    root,
    from_=35, to=100,
    orient=tk.HORIZONTAL,
    command=on_slide,
    bg="black", fg="white",
    troughcolor="#333",
    highlightthickness=0,
    showvalue=False,            # no number next to the slider
    sliderrelief="flat",
)
slider.set(int(alpha * 100))
slider.pack(fill=tk.X, padx=20, pady=10)

def bump(d): slider.set(max(25, min(100, slider.get() + d)))
for k, d in (("<Left>", -3), ("<Down>", -5), ("<Right>", 3), ("<Up>", 5)):
    root.bind(k, lambda e, d=d: bump(d))
root.bind("<Escape>", lambda e: root.destroy())
root.mainloop()
