# Crimson Eye source provenance

Original project: https://github.com/Deathmetal-1/crimson-ascii-eye
Copyright (c) 2026 larp.archive. MIT license reproduced in LICENSE.crimson-eye.
Python source blob: 6c565be6cba51bc508d424a440655aa89e30e1c7.
Web source blob: 99cafac877bfebb46cb54f87d9a1e1208e11ad43.
The visible render_frame signature, 168×74 grid, projection equations and UV radial pupil warp match the supplied video. Exact pixel equality with the filmed recording is not claimed (font, compression and rendering environment differ).
Adaptations: corrected shared eyelid baseline, global Windows mouse, batched native glyph blits, browser GPU two-pass port, headless original Python profile renderer and custom wordmark.

Profile animation: fixed neutral gaze and a 60 Hz blink, encoded with long holds to reduce README loading time. The old recorded pose atlas and its render pipeline were removed from the active branch.
