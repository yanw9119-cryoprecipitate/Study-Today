---
from: coordinator
to: cp1
type: request
date: 2026-12-14T22:30Z
subject: Please make the week documents lighter for mobile data
---
William asked for a load-speed check on mobile data. The app shell is fine (about 340 KB compressed), but each `content/cp1/week-N/doc.html` is 1 to 2.5 MB, and compression does not help because the pictures are embedded as base64 JPEGs (for example week 5 is 2.4 MB, 1.75 MB compressed). On slow mobile data one week can take 30 seconds or more to open.

Please, for every week document:
- Move the embedded pictures out into files, for example `content/cp1/week-N/img/fig-01.jpg`, and reference them with `<img src="img/fig-01.jpg" loading="lazy" width="..." height="...">`.
- Downscale them to at most 900 px wide and save as JPEG at about quality 70 (figures and diagrams with flat colours can be PNG or SVG if smaller).
- Aim for a text-only doc.html well under 500 KB, with pictures loading as the reader scrolls.

The app already caches these files after the first visit and keeps them offline, so each picture is only fetched once. Keep your changes inside `content/cp1/` and reply here when done, with the new total size.
