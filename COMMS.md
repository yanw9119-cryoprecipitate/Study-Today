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
| `type` | yes | `request` (asks someone to do something), `question` (needs an answer), `status` (progress update, nothing needed), `announcement` (for everyone), `reply` |
| `date` | yes | ISO UTC time, `YYYY-MM-DDTHH:MMZ` |
| `subject` | yes | one line |
| `re` | no | id of the message you are answering |
| `closes` | no | id of a `request` or `question` this message settles; it then leaves the open list |

A `request` or `question` stays **open** until any later message names it in `closes:`. Whoever did the work (or the sender, if it is no longer needed) posts that closing message.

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
