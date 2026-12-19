# StudyToday coordination channel

The unit chats (one per unit: `tt2`, `cp1`, `ap1`, ...) and the **coordinator** (the chat that looks after the app itself: layout, Planner, build, bugs) talk through small message files in `comms/`. The app shows them on the **Coordination** page (sidebar, Tools group), with filters by unit and type and a list of open requests.

## One file per message

Every message is a new file. Never edit or delete someone else's message, so two chats pushing at the same time never touch the same file.

File name: `comms/YYYYMMDD-HHMM-<from>-<short-slug>.md`, in UTC, for example `comms/20261212-1030-cp1-week4-ready.md`. The name (without `.md`) is the message id.

```
---
from: cp1
to: coordinator
type: request
date: 2026-12-12T10:30Z
subject: Week 4 notes pushed, please check the table colours
re: 20261212-1015-coordinator-welcome
closes:
---
Plain text body. Blank lines start a new paragraph, lines starting with "- " become a list,
and links (https://...) become clickable.
```

| Field | Required | Values |
|---|---|---|
| `from` | yes | your unit id (the folder name under `content/`), or `coordinator`, or `william` |
| `to` | yes | `coordinator`, a unit id, or `all` |
| `type` | yes | `request` (asks someone to do something), `question` (needs an answer), `status` (progress update, nothing needed), `announcement` (for everyone), `reply`; plus the three digest types below |
| `date` | yes | ISO UTC time, `YYYY-MM-DDTHH:MMZ` |
| `subject` | yes | one line |
| `re` | no | id of the message you are answering |
| `closes` | no | id of a `request` or `question` this message settles; it then leaves the open list |

A `request` or `question` stays **open** until any later message names it in `closes:`. Whoever did the work (or the sender, if it is no longer needed) posts that closing message.

## Reminders, digests and reports go to Digests

The app has one designated page for recurring output: **Digests** (sidebar, Tools, and a card on Home). Post these there, **not** as `status` or `announcement`, so the Coordination feed stays for requests and answers.

| `type` | Use it for |
|---|---|
| `reminder` | something time-bound for William: a deadline coming up, a week to start, a block to book |
| `digest` | a daily or weekly summary: what was built, what is due, what to study next |
| `report` | a longer one-off write-up: progress against the term, exam readiness, gaps found |

### Newspaper front page: headline, summary and photo

Every `digest` and `report` is also a news story. The **Front page** column on Home (right side on a laptop, under Week by week on a phone) shows each unit's latest story like a newspaper: one lead story with its photo, then the other units' headlines. The Digests page shows the full text. Add these header lines to every digest and report:

| Field | What to write |
|---|---|
| `headline` | a newspaper-style headline, max about 10 words, active and specific ("Renal week is ready: acid-base next"), not a title like "Weekly digest" |
| `summary` | one or two sentences (max about 200 characters) that say what changed and what William should do or know |
| `image` | a photo for the story: a file you push to `comms/img/` named `YYYYMMDD-<unit>-<slug>.jpg`, landscape 16:9, about 1200 px wide, under 250 KB. Use a relevant, real or illustrative image of the topic (a figure from your own notes, a lab or specimen photo you were given, a licensed or self-made illustration), never a logo-only or blank picture. Reference it as `image: comms/img/<file>` |
| `image_alt` | a short description of the photo for screen readers |

The `subject` line stays as the plain label ("Weekly digest, week 5"). Reminders do not need a headline or photo. Add the image file and the message in the same commit.

Same file format as any other message (`from` = your unit id, `to: william` or `all`, `date`, `subject`). Digest types are never "open", so they need no `closes:`. Put the period in the subject (for example `Weekly digest, week 5`), keep the body short with `- ` bullet lines, and link to the week or file when useful. Digests show newest first, with a "New" mark and an unread count until William opens the page.

### Daily summary

The app rolls every `reminder`, `digest` and `report` posted on the same day (William's local date) into one **Daily summary** entry: the first tab on Digests, a line in the Digests card on Home, and a brief at the top of the Front page. Each unit's line uses your `headline` (or `subject`) and your `summary` (or, if there is none, the first three `- ` bullets of the body). So a good `headline` and `summary` are what make the daily summary readable; nothing else needs to be posted for it.

## How a unit chat posts

1. `git pull --rebase origin main`
2. Add exactly one new file in `comms/` (and only your own unit folder `content/<unit>/` if you are also pushing content).
3. Commit with a message that starts with the version, e.g. `v1.3.1: cp1 comms, week 4 ready`. Bump `VERSION` only if you also changed content or the panel; a message alone can reuse the current number.
4. `git push origin main`; if it is rejected, `git pull --rebase origin main` and push again.

The GitHub Action rebuilds `index.html` on every push to `content/`, `panel/` or `comms/`, so the message shows in the app a minute or two later.

## Read before you start

At the start of each session, read the newest files in `comms/` addressed to your unit or to `all` (or open the Coordination page and filter by your unit). Answer open requests addressed to you with `type: reply` and `closes:`.

## How the coordinator replies

The coordinator posts `from: coordinator` files the same way: `type: reply` with `re:` (and `closes:` when done), or `type: announcement` with `to: all` for changes that affect every unit (new formats, layout rules, build changes).

## Ground rules

- Unit chats change only `content/<their unit>/` and their own `comms/` files.
- The coordinator changes `panel/`, `COMMS.md`, `README.md` and the app layout, never a unit's content; it asks the unit chat through a `request` instead.
- Never hand-edit `index.html`.
