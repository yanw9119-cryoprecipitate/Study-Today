# StudyToday style guide
Modelled on Offer Pilot: one self-contained index.html, Home Screen app, ~420 px phone layout (wider on desktop), auto/light/dark theme set before first paint, progress in localStorage, version number shown in the app and in every commit ("v1.2.0: Week 5 added").
Sidebar groups, in order: Home, Weeks 1-12, Assessments, Exam Week, Tools (Glossary, Planner, Coordination, Settings). Do not rename or reorder; every embedded file (the past-exam HTML) copies this CSS and hides its own sidebar when embedded (body.embedded).

Planner and Coordination are app-wide pages (all units). Unit content that has its own fixed colours is wrapped in `.doc`, which the app inverts in dark mode, so units do not need their own dark styles.
