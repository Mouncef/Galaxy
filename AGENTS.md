# Repository Guidelines

## Project Structure & Module Organization
Main gameplay lives in `main.py` (Kivy widgets, rendering, audio cues) while layout definitions sit in `menu.kv` and `galaxy.kv`. Supporting logic is split into `transforms.py` for perspective math and `user_actions.py` for keyboard/touch handling. Reusable assets are under `assets/` (`images/`, `fonts/`, `audio/`), and archival references stay zipped inside `RESSOURCES.zip`. Keep experiments or throwaway scripts in a separate folder so the root stays focused on the app entry points, the `test_sound.py` harness, and the KV layouts.

## Build, Test, and Development Commands
Use the system Python that already has Kivy installed; activate `.venv` if you rely on the provided environment. Common workflows:

```
python main.py          # launch the Galaxy runner with the default window size
python test_sound.py    # validate audio asset discovery and playback
python -m pip install -r requirements.txt  # refresh dependencies if the file is added
```

Always run `python main.py` once before filing a PR to ensure real-time rendering, controls, and sounds still behave correctly.

## Coding Style & Naming Conventions
Follow standard PEP 8 (4-space indents, snake_case for functions, CapWords for classes). Module-level constants already use ALL_CAPS; mirror that for new timing or sizing knobs. KV ids should stay lowercase and descriptive (`menu_widget`, `score_label`). Keep render math and input logic in their dedicated modules and guard platform-specific code with helper functions such as `is_desktop()` for clarity.

## Testing Guidelines
There is no automated suite yet, so rely on targeted scripts. Add lightweight smoke scripts similar to `test_sound.py` whenever you introduce new subsystems (e.g., physics, scoring). Name tests `test_<feature>.py` and place them beside the code they exercise until a `/tests` package becomes necessary. When feasible, isolate logic into pure functions in `transforms.py` so they can be exercised without booting the Kivy loop.

## Commit & Pull Request Guidelines
Keep commits focused: one gameplay tweak, one asset update, or one tooling change per commit. Use concise, imperative messages (`Add parallax tiles`, `Refactor touch controls`). PRs should describe gameplay impact, include reproduction steps (`python main.py`), mention updated assets (`assets/audio/begin.wav`), and link back to any Udemy lesson or issue reference that motivated the change. Capture screenshots or short clips whenever you adjust the UI so reviewers can validate without running the app immediately.
