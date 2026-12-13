# StudyToday style guide
Modelled on Offer Pilot: one self-contained index.html, Home Screen app, ~420 px phone layout (wider on desktop), auto/light/dark theme set before first paint, progress in localStorage, version number shown in the app and in every commit ("v1.2.0: Week 5 added").
Unit choice is a block of tiles: "Your units" at the top of Home (prefix, name, code, current week, next deadline, studied bar) and small tiles at the top of the sidebar; on phones a unit pill in the top bar jumps to it. Sidebar groups, in order: Unit tiles, Home, Weeks 1-12, Assessments, Exam Week, Tools (Glossary, Planner, Calendar, Coordination, Settings). Do not rename or reorder; every embedded file (the past-exam HTML) copies this CSS and hides its own sidebar when embedded (body.embedded).

Planner and Coordination are app-wide pages (all units). Unit content that has its own fixed colours is wrapped in `.doc`, which the app inverts in dark mode, so units do not need their own dark styles.

Phone (under 760 px): a fixed bottom bar with icon tabs Home, This week, Planner, Calendar, More (More opens the sidebar). Keep page content clear of it (main has bottom padding).
Version badge: the build writes `<meta name="st-build" content="VERSION BUILD">` near the top of index.html; the app compares it with the live site and shows "update ready" (and reloads by itself just after opening). Keep that meta tag in the first 4 KB.
Term dates live in `panel/calendar.json` (CQU terms, census, breaks, exams, Victorian public holidays). The Term planner, Calendar and "Add to calendar" read it; unit chats only need week dates and `due_date`s in their panel-config.json.
Settings is a grouped list (Appearance, Your progress, Calendar, Updates, About). Backups hold every localStorage key, so new progress features are backed up without changes.
