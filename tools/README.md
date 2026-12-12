# tools/

Build scripts and templates for this site. **These copies are the source of truth** — when a new
question type needs a template change, edit `week_template.html` here and commit it, so every later
week (and every later Claude session) gets it.

- `build_week.py data/weeks/Wnn.json OUT` — TOEIC week page (+ TTS audio) from `week_template.html`
- `build_hub.py .` — rebuild `index.html` from `data/*.json` and `data/cards/*.json`
- `add_audio.py REPORT.html 口說/分析報告/audio` — TTS for a speaking report (`report_template.html` = example report)
- `make_cards.py data/weeks/Wnn.json 多益/Wnn > data/cards/toeic-Wnn.json` — review cards from a week's theme vocab
- `week_helpers.py` — helpers used by the per-week build scripts (old-notes words, handout question/script parsers, passage crops, Part 3/4 sets)
- `pdf_tools.py`, `transcribe.py`, `old_notes.py`, `lesson_info.py` — input helpers
- `data/weeks/Wnn.json` — source data of each week page (rebuild any week after a template change)

Section types the week template supports (add new ones in `week_template.html`, list them here):
- Part 1 photos: `part1.example`, `part1.drill` (✓/✗ statements), `part1.practice` (photo MC) — with original audio + continuous play
- `phrases`, `vocab` word cards
- `quizzes` (MC, optional `passage` / `passageImg`, `nums`, `prefix` for the ⑤⑥⑦ heading, per-option notes `on`, key vocab `vn`)
- generic `sections: [{id, title, intro, cont, blocks}]` (W02+). `cont` adds a continuous-play button over the section's audio.
  Block types (`h` = optional sub-heading):
  - `text {html}`, `img {src, caption}`, `table {head, rows}`, `list {items:[{en, hl, zh, orig}]}`
  - `qa {items:[{q, qzh, as:[{en, zh}], note}]}` (Part 2 question → responses), `cards` (word cards)
  - `mc {qs, listen, hideStem, nums, note}` — each q `{stem, stemEn, o, a, e, orig, on, vn, img}`
  - `tf {sets:[{q, img, orig, items:[{en, ok, why, orig}]}]}` (✓/✗ statements)
  - `set {sets:[{title, orig, origQ, img, qs, nums, script, scriptNote, zh}]}` (Part 3/4 conversation or talk + graphic)
  - `passage {sets:[{title, img | text, qs, nums}]}` (Part 6/7)
  - `gap {items:[{t:'Where do you [come] from?', sp, e, say, orig}], bank, nonum, noFull}` — typed fill-in; `[a|b]` = accepted answers
  - `match {left, right, ans:[index into right], e, spkLeft, spkRight}` — dropdown matching
  - `script {title, orig, lines}` — collapsible tapescript with the original-audio button
  - `qa` options: `hide` (answers behind a button, `hideLabel`), `num`, `note`
- `vocabTitle` overrides the vocab section heading; `vocab` and `quizzes` are optional
- Other books reuse this template: set `prefix`, `tag`, `label`, `file`, `store` (localStorage prefix), e.g. `data/headway/U01.json`
  (built by `data/headway/build_U01.py`) → `Headway/U01/`. Hub lists Headway units from `data/headway.json`.

## Shared script and word book
- `assets/el.js` is loaded by every page (templates include it before `</body>`). It adds the
  "＋ 加入單字本" popup on text selection, the 📒 floating link, Google sign-in (set `CLIENT_ID`,
  scope drive.file) and word-book sync to the Drive file `english_learning_wordbook.json`.
- `單字本/index.html` shows the book: Claude-written entries from `data/wordbook/rich.json`
  (audio in `單字本/audio/`), otherwise dictionaryapi.dev + MyMemory auto data.
- To curate: read the Drive word-book file with the Drive connector, write entries for words not in
  rich.json, then `python3 tools/wordbook_enrich.py new.json`.
