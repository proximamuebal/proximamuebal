# Crimson Eye — original native engine

Based on [Crimson ASCII Eye by larp.archive](https://github.com/Deathmetal-1/crimson-ascii-eye), MIT ([license](LICENSE.crimson-eye)).

1. Download the repository ZIP: [Download ZIP](https://github.com/proximamuebal/proximamuebal/archive/refs/heads/main.zip), extract it.
2. Install Python 3, then in the extracted folder run `python -m pip install -r requirements-eye.txt`.
3. Run `python crimson_eye.py`.

Windows: the 1008×740 pygame window follows the global desktop pointer, even when it leaves the eye window. Click inside the eye to blink and glitch; Space blinks; G glitches; Esc exits. No camera, no networking. Original 168×74 spherical engine. The browser version tracks inside its own viewport; use the native app for global tracking.

Browser: open `docs/eye/index.html` locally. WebGL2 renders the entire scene live; `docs/eye/compat.html` is the upstream Canvas compatibility version.