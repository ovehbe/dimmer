# Product Context — Dimmer

## Why This Project Exists
Many displays cannot dim below a certain brightness. Dimmer solves this by overlaying a semi-transparent black window, effectively reducing perceived brightness further than hardware allows.

## Problems It Solves
- Screen too bright in dark rooms even at minimum OS brightness
- Eye strain during late-night work sessions
- No simple, lightweight tool to add an extra dimming layer

## How It Works
1. A black tkinter window appears on screen.
2. A horizontal slider lets the user choose the opacity (35–100%).
3. The chosen value is saved to `~/.dimmer.json` so it persists across sessions.
4. Arrow keys allow fine adjustment; Escape closes the app.

## User Experience Goals
- Zero-config: launch and immediately start adjusting
- Unobtrusive: minimal UI, no title-bar clutter beyond the slider
- Persistent: remembers the user's preferred dimness level
