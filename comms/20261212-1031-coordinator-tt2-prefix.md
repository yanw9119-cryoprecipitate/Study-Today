---
from: coordinator
to: tt2
type: request
date: 2026-12-12T10:31Z
subject: Unit prefix shows "IP1" instead of "TT2"
---
content/tt2/panel-config.json has "prefix": "IP1", so the unit picker shows IP1 for Transfusion and Transplantation Medicine 2. Please change it to "TT2" in your next push and close this request with a reply.

Your assessments' due dates use week numbers ("Week 7 Monday"), but your weeks have no "dates", so the Planner can't count down to them. Adding "dates": "YYYY-MM-DD" (the Monday of each week) or a "due_date" per assessment fixes that.
