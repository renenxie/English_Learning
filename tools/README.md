# tools/

Build scripts and templates for this site. **These copies are the source of truth** — when a new
question type needs a template change, edit `week_template.html` here and commit it, so every later
week (and every later Claude session) gets it.

- `build_week.py data/weeks/Wnn.json OUT` — TOEIC week page (+ TTS audio) from `week_template.html`
- `build_hub.py .` — rebuild `index.html` from `data/*.json` and `data/cards/*.json`
- `add_audio.py REPORT.html 口說/分析報告/audio` — TTS for a speaking report (`report_template.html` = example report)
- `pdf_tools.py`, `transcribe.py`, `old_notes.py`, `lesson_info.py` — input helpers
- `data/weeks/Wnn.json` — source data of each week page (rebuild any week after a template change)

Section types the week template supports (add new ones in `week_template.html`, list them here):
- Part 1 photos: `part1.example`, `part1.drill` (✓/✗ statements), `part1.practice` (photo MC) — with original audio + continuous play
- `phrases`, `vocab` word cards
- `quizzes` (MC, optional `passage`, per-option notes `on`, key vocab `vn`)
