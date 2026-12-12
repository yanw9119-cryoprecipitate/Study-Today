# StudyToday
One combined interactive study site for the unit (weeks, flashcards, glossary, assessments, exam practice), built like Offer Pilot: a single `index.html` installable on a phone Home Screen, published with GitHub Pages.

- Each unit is its own section: `content/<unit>/` (e.g. `content/tt2/`, `content/cp1/`) with `panel-config.json`, `week-N/`, `exam/`, `assessment-<name>/`. Each chat pushes only its own unit folder and sub-folder; pull first, rebase and retry if rejected.
- A GitHub Action (or `python3 panel/build_panel.py`) rebuilds `index.html` from `content/` on every push. Never edit `index.html` by hand.
- Content formats are described at the top of `panel/build_panel.py`. Layout rules: `panel/STYLE.md`.
- Commits start with the version, e.g. `v1.0.0: first build`. Bump the number in `VERSION`.
- Settings > Pages: deploy from branch `main`, folder `/ (root)`.
