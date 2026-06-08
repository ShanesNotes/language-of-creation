In `/home/ark/language-of-creation`, act as the user-designated council scribe for Pageau Chapter 31.

First verify all independent journals are present and valid:

```bash
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter 31 --agents codex,claude,grok --check-only --json
```

Source first-pass journals:

- `agent_wikis/codex/ch031-first-pass.md`
- `agent_wikis/claude/ch031-first-pass.md`
- `agent_wikis/grok/ch031-first-pass.md`

Write the final council synthesis at:

- `wiki/sources/council-synthesis-ch031.md`

Use the project-local `loc-council-synthesis` workflow and preserve Phase 1 clean-room boundaries. Do not leave `[Scribe:` or `[User-designated scribe:` scaffold placeholders in the final page. Do not write `captures/pageau/loose/ch031.json` unless separately acting as the council scribe for the optional capture step.

Validate the final page before reporting completion:

```bash
python3 - <<'PY'
from pathlib import Path
from loc_core.capture import validate_council_synthesis_file
print(validate_council_synthesis_file(Path('wiki/sources/council-synthesis-ch031.md'), Path.cwd()))
PY
```

End by reporting the synthesis path and whether validation passed.
