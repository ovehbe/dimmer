# Project Brief — Dimmer

## Overview
Dimmer is a lightweight desktop utility that places a black overlay window on screen with adjustable opacity. It lets users dim their display beyond the OS-level minimum brightness — useful for working in dark environments or at night.

## Core Requirements
- Full-screen-capable black overlay window
- Slider control to adjust overlay opacity (transparency)
- Persist the last-used opacity value between sessions
- Always-on-top so the overlay stays above other windows
- Keyboard shortcuts for fine-grained control
- Escape key to quit

## Goals
- Minimal footprint — single Python file, no external dependencies beyond the standard library
- Instant startup, no installation step
- Cross-platform where tkinter is available (Linux, macOS, Windows)
