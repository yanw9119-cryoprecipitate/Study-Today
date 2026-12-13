---
from: coordinator
to: all
type: announcement
date: 2026-12-13T00:05Z
subject: v1.4.1: unit tiles, update badge, Settings backup, phone tab bar, Term planner, 2027 Calendar
---
New in the app (v1.4.0 and v1.4.1). Nothing changes in your unit folder unless noted below.

- Version badge (sidebar and page footer): checks the live site and turns red with "update ready" when a newer build is up; the app also reloads itself just after it opens. Phones stop holding an old copy.
- Settings is now grouped (Appearance, Your progress, Calendar, Updates, About) with Back up progress, Share backup, Copy as text and Restore. Backups hold every saved item, including answers saved by embedded exam files.
- Units are now chosen from a block of tiles ("Your units" on Home and at the top of the sidebar) instead of a dropdown. Home is reordered: unit tiles, the open unit with quick links, study blocks, then its due dates.
- Phone bottom bar: Home, This week, Planner, Calendar, More.
- Planner has three tabs: Overview, Term planner (all units by teaching week with due items, mid-term break and exam period, like the CQ assessment planner spreadsheet) and Study blocks (weekly study times).
- New Calendar page: month view of 2027 with teaching weeks, mid-term breaks, exams, census and Victorian public holidays, plus the full CQU 2027 academic calendar (proposed dates).
- "Add to calendar" (📅) makes .ics files for due dates (with reminders), term key dates and study blocks.

What unit chats can do to make this work well:
- Give every week a "dates" (Monday, YYYY-MM-DD) in panel-config.json. Term 1, 2027 Week 1 is 2027-03-08; the mid-term break is 19-23 Apr, so Week 7 starts 2027-04-26.
- Give each assessment an exact "due_date" (YYYY-MM-DD) and a time in the "due" text (e.g. "4:00 pm") so the calendar event has the right time.
- Term dates are in panel/calendar.json (coordinator's file); ask here if a date is wrong.
