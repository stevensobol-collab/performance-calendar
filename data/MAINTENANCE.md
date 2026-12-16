# Performance Calendar: maintenance guide (website edition, Dec 16, 2026)

This repository is the master record for the Performance Calendar project: NYC public performances by the FY2027 grantee organizations plus the "Other" organizations. Call the project only "Performance Calendar" on the website, in email and in this repository.

It is shown in three places:
- The website, published from this repository with GitHub Pages: https://stevensobol-collab.github.io/performance-calendar/ (main calendar, `index.html`) and https://stevensobol-collab.github.io/performance-calendar/tonight/ (friends' page "What to do tonight?", `tonight/index.html`).
- The project's Google Calendar (ID in `data/orgs.json`, field `calendar_id`).
- A spreadsheet, FY2027_Org_Websites_and_Performances.xlsx (built by `python3 tools.py xlsx`, sent to the user, not committed).

The old Claude artifact pages (moved here on Dec 5, 2026) are retired. Never publish to or edit them.

| File | What it is |
|---|---|
| `data/events.json` | Every performance on the website. **Every entry here is already in the Google Calendar** (one calendar event per timed entry). |
| `data/orgs.json` | The organizations: name, website, quarter (Q1–Q4 or Other) and note. Also the Google Calendar ID. |
| `data/venue_rules.json` | Rules that group hall names into the venue dropdown, plus the venues in "Lincoln Center campus (all spaces)". |
| `data/org_news.json` | Articles about the organizations themselves ("Organizations in the news"). `tools.py page` drops articles older than 60 days. |
| `data/picks.json` | Steven's picks: a list of event keys `start|title|organizations`. |
| `data/gaps.json` | Organizations with no dates found or only partial listings (the spreadsheet's "Gaps & Notes" tab). |
| `data/page_template.html.txt`, `data/friends_template.html.txt` | Page templates (`__DATA__`, `__NEWS__`, `__LC__`, `__PICKS__` placeholders). |
| `tools.py` | Run from the repository root: `check`, `canon`, `page` (index.html), `friends` (tonight/index.html), `xlsx`, `rotation`. |

## Publishing
1. `python3 tools.py check`, `python3 tools.py canon`, `python3 tools.py page`, `python3 tools.py friends`. `page` must report all of Steven's picks matched.
2. Commit `data/`, `index.html` and `tonight/index.html` and push to `main`. A daily press task also pushes every morning: always `git pull --rebase` before you start editing and again if a push is rejected, then rebuild and push.
3. GitHub Pages publishes within a few minutes; check the live site with WebFetch.
4. **Both pages are rebuilt together every time** the data changes.

## Friends' copy: "What to do tonight?" (added Oct 21, 2026)
- Same data and features as the main page, but no Quarter filter and no Q1–Q4/Other badges, and no Anne-Marie McDermott (`mo`) events.
- Built by `python3 tools.py friends` into `tonight/index.html`.

## Steven's picks (main page only)
- Shown to everyone as a pink "♥ Steven's pick" label and a "♥ Steven's picks" filter. Stored in `data/picks.json` (event keys `s|t|o`).
- A pick is matched by start, title and organizations. When you change a picked event's title or start (an approved change, a merge of duplicates), change its key in picks.json too.

## events.json fields
- `k`: event kind.
  - `t`: timed, 2 hours.
  - `r`: all-day. `e` is the exclusive end date. A one-day `r` is a single show whose time is in `n`.
- `s` / `e`: start and end. For `t` these are local NYC date-times (`2027-03-08T20:00:00`); for `r` they are dates.
- `t`: title.
- `o`: organization(s), joined with ` / ` when two organizations list the same event.
- `v`: venue.
- `u`: ticket URL.
- `n`: schedule or time note (for `r` only).
- `c`: category.
  - `D` = Dance
  - `M` = Music
  - `T` = Theater
  - `O` = Opera
- `q`: quarter of the first organization.
- `g`: venue group. Recompute it with `python3 tools.py canon`.

## Google Calendar rules
Every new event follows these rules:
- **Calendar ID:** the one in `orgs.json`.
- **Title:** `{q}: {title} @ {organizations}`.
- **Location:** venue.
- **Description:** `Tickets: {url}`. For runs, add a second line `Schedule: {n}`. For one-day all-day events, add `Time: {n}`.
- **Color:** Dance `4` (Cherry Blossom), Music `10` (Basil), Theater `6` (Tangerine), Opera `7` (Cobalt).
- **Settings:** timeZone `America/New_York`, `useDefaultReminders: false`, `notificationLevel: NONE`.
- **Timed shows:** 2 hours long. If several show times fall on one day, create one event per show time.
- **Runs** (3 or more performances of one production on nearby dates — rule changed Oct 7, 2026 at the user's request): one all-day multi-day event, with an exclusive end date, and the schedule in the description.
- **1 or 2 performances:** each performance is its own event. Use a timed event when the time is known; otherwise use an all-day event on that date with `Time: see ticket page`.
- **Exceptions:** Metropolitan Opera and New York Philharmonic performances are always separate events, never runs. Recital series and concert cycles with different programs each night (for example Juilliard chamber recitals, Carnegie Hall's Quatuor Ébène and Igor Levit cycles) also stay separate.
- **No time posted (e.g. La MaMa):** still add the show, as all-day events without a time.
- **Past events:** skip anything already over.

## "Other" organizations (added Oct 7, 2026; label "Other" set on Oct 19, 2026 at the user's request)
- **Group:** 15 more organizations (Music Mondays and Anne-Marie McDermott added Dec 3, 2026), tagged `Other` in place of a quarter (Google Calendar title prefix `Other:`, `q` = "Other", and an Other filter on the page). They are listed in orgs.json with quarter "Other". Always call this group "Other".
- **Ticketed shows only:** for The Stone, Barbès, The Tank and Jalopy Theatre, skip free sets, jams and open mics.
- **Couldn't be read from here on Oct 7:** The Stone (security certificate error), Jalopy (calendar at jalopytheatre.netlify.app/performances and viewcy.com/o/jalopytheatre), Powerhouse Arts, New American Ensemble (newamericanensemble.org), BAAD! and the Snug Harbor calendar. Try them again in each update.

## Research rules
- **Exclusions the user confirmed (Oct 6, 2026; changed Nov 3, 2026):** keep leaving out community gatherings, workshops and classes, master classes, fundraising dinners, film screenings and broadcasts, and auditions, juries and competitions. Performance galas and free public celebrations with performances (e.g. La MaMa's block party) stay in. One exception: the Oct 16 Yungchen Lhamo cultural gathering was added at the user's request.
- **Talks and readings are IN (Nov 3, 2026, the user's wife's decision):** include public talks, conversations, panels, lectures and lecture-demonstrations (e.g. CMS Inside Chamber Music, Graham Studio Series talks), staged readings and new-play festivals (e.g. Irish Rep New Works Fall Festival, EST Youngblood), and participatory concerts such as Lincoln Center's Come & Sing and free hosted song clubs. Give them the category of the art form they are about (a dance talk = D, a music lecture = M, a play reading = T).
- **Period:** NYC five boroughs only. Public performances only: ticketed, or free and open to all.
- **Skip:** classes, master classes, auditions, private events and fundraising dinners.
- **Year:** confirm the year on the page; never guess dates.
- **Merging:** when two grantee organizations list the same event, keep one entry and list both organizations.
- **Categories:** ask the user when a category is unclear.

## Monthly update (first Monday of each month)
1. Clone or pull this repository fresh (a daily press task changes events.json and org_news.json every morning).
2. Check each organization's website for new or changed performances through the current end date of the calendar.
   - Focus first on organizations listed in `gaps.json` or whose season wasn't announced.
   - **Cross-check big presenters (added Oct 28, 2026):** some sites build their event lists with JavaScript, so a page read can look nearly empty (92NY, Park Avenue Armory). For each large presenter, compare events.json against (a) the presenter's season/featured pages and individual series pages (e.g. bigseason.92ny.org/concerts, armoryonpark.org recital-series and artists-studio pages) and (b) Bachtrack's venue listing (bachtrack.com/venue/...), and add anything missing.
   - **Duplicates:** when two organizations list the same performance, combine them into one entry with both organizations (`o` = "A / B"), keep the more specific time, venue and ticket link, and move any of Steven's picks to the combined entry's key.
   - The Met and Carnegie Hall block automated reading. Ask the user to open their calendars in Chrome (month view), then read their screen, one month at a time.
3. **Additions:** add them to `events.json`, create them in Google Calendar, update `gaps.json`, publish (see "Publishing"), and build the spreadsheet with `python3 tools.py xlsx` and send it to the user.
4. **Changes and cancellations** (new date or time, cancelled show): **don't apply them automatically.** List them for the user and apply only what they approve. Changing a calendar event means finding it with `list_events` by title and date.
5. Send the user a short summary: what was added, what changed, and what still needs their help.

## Press links (field `a` in events.json)
Each event may carry `a`: a list of `{k: type, o: outlet, h: headline, u: url}`, shown on the page under the event.
- **Types:** Review, Review (earlier run), Interview, Feature, Preview, News.
- **Sources:** independent publications only (Substack per the rule below), about this specific production or run. Never the organization's own site, ticket sellers, press releases or reposts of them, or listings. Only URLs actually seen in search results or fetched.
- **The user asked:** never include casting announcements (who's been cast, who joins or replaces, "full cast set" stories).
- **Daily press task:** the scheduled task "Performance Calendar: daily press check" adds press links and organization news every morning, pushes to this repository and emails a digest.

## Substack (added Oct 19, 2026, at the user's request)
- A Substack newsletter counts as an independent publication when its writer is a working or former critic or arts journalist for a recognized outlet (check the About page or bio if unsure). Outlet name: "Writer Name (Substack)", or the newsletter's own name if it is a publication (e.g. Broadway Journal).
- Personal blogs and audience-member newsletters still don't count.

## Organizations in the news (field list in `data/org_news.json`, added Oct 19, 2026)
The user asked for any coverage of the grantee organizations themselves: news, profiles, interviews, leadership changes, season or funding news, reviews of past or out-of-window performances, obituaries of key figures.
- **Entry:** `{d: published date YYYY-MM-DD, g: [organization names exactly as in orgs.json], k: type, o: outlet, h: exact headline, u: url}`. Types: News, Profile, Interview, Feature, Review, Opinion, Advocacy (unsigned).
- **Advocacy (unsigned)** (added Oct 19, 2026, at the user's request): campaign or advocacy pieces about a grantee published without a named author (e.g. the "Save The Apollo" Substack) go on the page with the type "Advocacy (unsigned)". The page shows them with a highlighted label and the note "Published without a named author; its claims haven't been independently verified." Outlet name: the publication's own name plus the platform, e.g. "Save The Apollo (Substack)". Use them only when they are public and specifically about the organization; never repeat their allegations as fact in the digest or anywhere else. A signed advocacy or opinion piece by a named person uses the type Opinion. Social-media posts still don't count.
- **Where it goes:** an article about a production on the calendar within the press window goes under that production (`a` in events.json). It goes here instead when it is about the organization in general, about a past or out-of-window performance, or when that production already has its maximum links.
- **Same source rules as press links:** independent publications only (plus qualifying Substacks), no casting announcements, no press releases or reposts of them, no organization's own site, ticket sellers, listings or social media; only URLs actually seen; exact headlines. Only articles published in the last 60 days; skip URLs already in org_news.json or in any event's `a`.
- **Rotation:** `python3 tools.py rotation` prints the daily sweep (about 20 big institutions, a few combined searches each day) and today's rotation group (every other organization is covered once a week, 1 search each).
- **Monthly updates and other tasks** must download `data/org_news.json` with the other data files, or `tools.py page` stops.

## Planned extension
In spring 2027, add July and August 2027 performances the same way.

## Anne-Marie McDermott (added Dec 3, 2026, at the user's request; 15th "Other" organization)
- Source: https://www.annemariemcdermott.com/calendar. Most of her concerts are outside NYC. For each: title as listed, venue = "City, ST" (or "City, Country"; NYC concerts keep the hall name), ticket link `u` = that event's "View Event" page on her site.
- **Main page and Google Calendar only:** every one of her events carries `"mo": 1`, and `python3 tools.py friends` leaves `mo` events out of the friends' page ("What to do tonight?").
- Out-of-town cities are grouped as "Outside NYC" in the venue dropdown (rules at the top of venue_rules.json; add a rule for each new city).
- **Overlap with an existing NYC event:** keep the original event and add `"xo": "Anne-Marie McDermott"` to it. The page then also shows it when only the "Other" quarter is selected, labels it "Other · Anne-Marie McDermott", and finds it when searching her name. (First case: CMS Art of the Recital, Feb 18, 2027.) Don't change its title, start or organization, so picks and plans stay linked.
- Her multi-day festivals go on the page as one-day entries on the opening day, with "festival runs through …" in the note (the user asked on Dec 3, 2026), so they show in the day-by-day list rather than the closed "Running this month" box. The Google Calendar keeps them as multi-day events.
- Calendar window is Oct 2026–Jun 2027; her July–August 2027 dates (Toronto, Norfolk, Cleveland, Mexico City) wait for the summer extension.
