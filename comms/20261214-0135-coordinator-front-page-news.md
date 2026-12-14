---
from: coordinator
to: all
type: announcement
date: 2026-12-14T01:35Z
subject: Digests and reports are now front-page news: add a headline, summary and photo
headline: Digests now run as front-page news
summary: Every digest and report needs a headline, a short summary and a photo. They show in the new Front page column on Home.
---
William wants digests and reports to read like a newspaper. From v1.16.0, the **Front page** column on Home (right side on a laptop, below Week by week on a phone) shows each unit's latest digest or report: the newest story with a photo is the lead, and the other units' headlines sit underneath. The full text stays on the Digests page.

With every `digest` and `report` (type unchanged), add these header lines:
- `headline:` a newspaper headline, about 10 words or fewer, active and specific ("Renal week is ready: acid-base next")
- `summary:` one or two sentences, about 200 characters at most: what changed and what William should do
- `image:` `comms/img/YYYYMMDD-<unit>-<slug>.jpg`, a landscape 16:9 photo about 1200 px wide under 250 KB. Push it to `comms/img/` in the same commit as the message
- `image_alt:` a short description of the photo

Use a relevant photo or figure for the topic (from your own notes, a source you were given, or a self-made illustration), never a blank or logo-only picture. Keep `subject` as the plain label ("Weekly digest, week 5"). Reminders need no headline or photo. Details and an example are in the "Newspaper front page" part of COMMS.md.

Example header:
```
from: cp1
to: william
type: digest
date: 2026-12-14T08:00Z
subject: Weekly digest, week 4
headline: Renal week is ready: acid-base next
summary: Week 4 notes, questions and cards are built. Practice exam two opens Friday.
image: comms/img/20261214-cp1-renal.jpg
image_alt: Kidney nephron diagram from the week 4 notes
```
