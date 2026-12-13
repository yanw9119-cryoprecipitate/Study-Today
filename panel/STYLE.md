# StudyToday style guide
Modelled on Offer Pilot: one self-contained index.html, Home Screen app, ~420 px phone layout (wider on desktop), auto/light/dark theme set before first paint, progress in localStorage, version number shown in the app and in every commit ("v1.2.0: Week 5 added").
Unit choice is a block of tiles: "Your units" at the top of Home (prefix, name, code, current week, next deadline, studied bar) and small tiles at the top of the sidebar; on phones a unit pill in the top bar jumps to it. Sidebar groups, in order: Unit tiles, Home, Weeks 1-12, Assessments, Exam Week, Tools (Glossary, Planner, Calendar, Coordination, Settings). Do not rename or reorder; every embedded file (the past-exam HTML) copies this CSS and hides its own sidebar when embedded (body.embedded).

Planner and Coordination are app-wide pages (all units). Unit content that has its own fixed colours is wrapped in `.doc`, which the app inverts in dark mode, so units do not need their own dark styles.

Layout fits any window: fluid root font size, main max-width 1100 px centred (1900 px for the Term planner), no page-level horizontal scroll from 320 to 2560 px (wide tables scroll inside their own card). Phone (under 760 px): a fixed bottom bar with icon tabs Home, This week, Planner, Calendar, More (More opens the sidebar). Keep page content clear of it (main has bottom padding).
Version badge: the build writes `<meta name="st-build" content="VERSION BUILD">` near the top of index.html; the app compares it with the live site and shows "update ready" (and reloads by itself just after opening). Keep that meta tag in the first 4 KB.
Term dates live in `panel/calendar.json` (CQU terms, census, breaks, exams, Victorian public holidays). The Term planner, Calendar and "Add to calendar" read it; unit chats only need week dates and `due_date`s in their panel-config.json.
Settings is a grouped list (Appearance, Your progress, Calendar, Updates, About). Backups hold every localStorage key, so new progress features are backed up without changes.

v1.5 shell: sidebar groups are Unit tiles, Study (Home, All weeks, Assessments, Exam Week), Weeks (number chips: dashed = not built, tick = studied, ring = this week), Tools (All tools, Planner, Calendar, Glossary, Coordination), App (Settings). `#weeks` is the week overview (parts ready per week as Notes/Questions/Cards/Audio/Glossary chips, studied checkbox, dates); `#tools` is the tools hub; `#drill-all` mixes every built week's flashcards. Every week page has previous/next buttons and a Studied checkbox. Settings has a Text size control. Unit chats need no changes: the parts shown come from the files they already publish.

Button labels are one or two words (icon + word); longer explanations go in the small grey text under a row or in a tooltip. Google Calendar (Settings > Google Calendar): optional, browser-only sign-in with Google Identity Services; the client ID is public and set by the user (stored in localStorage key `gcid`); the access token (`gtoken`) is never included in backups; scope is only calendar.events (read and add events on the primary calendar). Without a client ID the .ics "Add to calendar" buttons keep working.

Calendar events (Settings > Calendar events): read-only events from a private iCal link or an imported .ics file, parsed in the browser (recurring events, exceptions, time zones). No Google account setup. The browser usually cannot fetch Google's secret iCal link (no CORS), so the file import is the reliable route. The link and file stay in localStorage (`icalUrl`, `icalData`) and are excluded from backups. Google sign-in (add events through the API) is kept under Settings > Advanced.

## v1.7.1 notes
- Home sections are `fold(id,title,body,def)` details cards; open/closed state in localStorage `sec`.
- Weak spots: `miss:<unit>` maps `week|front` to a miss count (Missed +1, Got it -1). `#drill-weak`, `#progress`.
- Coordination badge: red = open requests/questions addressed to william; accent = unread (`commsRead`, last 14 days). "New" chips use a snapshot taken when the page is opened.

## v1.7.2-1.7.3 windows
- Viewer pages get `body.vw` (full-width main). Iframes in `#view` are sized by `fitFrames()` to the window; `.doc` is zoomed 1.12/1.25/1.4 on wide screens. `goFull()` hides nav/tabbar (Expand/Exit, Esc). Exam keeps its own `exFull()`.
