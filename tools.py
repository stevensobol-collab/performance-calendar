# Performance Calendar - rebuild tools (website edition, Dec 5, 2026).
# The calendar is published on GitHub Pages from this repository. Run from the repository root.
#   python3 tools.py page     -> index.html (main calendar, standalone web page) from data/
#   python3 tools.py friends  -> tonight/index.html (friends' page "What to do tonight?")
#   python3 tools.py canon    -> recompute the venue group "g" for every event in data/events.json
#   python3 tools.py rotation -> print today's organization-news rotation group (1 of 7) and the daily big-institution sweep
#   python3 tools.py check    -> sanity checks (JSON parses, every event has the needed fields)
#   python3 tools.py xlsx     -> FY2027_Org_Websites_and_Performances.xlsx (spreadsheet; uses data/gaps.json; not committed)
# Steven's picks live in data/picks.json (a list of event keys "start|title|organizations").
import json, sys, os, datetime as dt
D_ = 'data/'
BIG = ["Metropolitan Opera", "Carnegie Hall", "Lincoln Center for the Performing Arts", "New York Philharmonic", "New York City Ballet",
       "American Ballet Theatre", "Brooklyn Academy of Music", "Public Theater", "Roundabout Theatre Company, Inc.", "Manhattan Theatre Club",
       "Vivian Beaumont Theater, Inc.", "Juilliard School", "Park Avenue Armory", "Jazz at Lincoln Center", "New York City Center",
       "Apollo Theater Foundation, Inc.", "Alvin Ailey American Dance Theater", "Joyce Theater Foundation, Inc.", "Metropolitan Museum of Art", "92nd Street Y"]
def jl(name): return json.load(open(D_ + name, encoding='utf-8'))
def jd(obj, name): json.dump(obj, open(D_ + name, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
def news_load():
    N = jl('org_news.json')
    cut = (dt.date.today() - dt.timedelta(days=60)).isoformat()
    N = sorted([z for z in N if z['d'] >= cut], key=lambda z: (z['d'], z['h']), reverse=True)
    jd(N, 'org_news.json')
    return N
def rotation():
    O = [o['name'] for o in jl('orgs.json')['organizations']]
    k = dt.date.today().toordinal() % 7
    print('Daily sweep (big institutions):'); [print('  ' + n) for n in BIG]
    print(f'Rotation group {k + 1} of 7 for {dt.date.today()}:'); [print('  ' + n) for i, n in enumerate(O) if i % 7 == k and n not in BIG]
def canon(v, rules):
    for s, c in rules:
        if s in v: return c
    return v.split(',')[0].replace(' (see site)', '').strip()
def standalone(html, title_note=''):
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            + html.replace('</style>', '</style>\n</head>\n<body>', 1) + '\n</body>\n</html>\n')
def build(template, D, N, vr, picks=None):
    t = open(D_ + template, encoding='utf-8').read()
    html = t.replace('__NEWS__', json.dumps(N, ensure_ascii=False, separators=(',', ':'))).replace('__DATA__', json.dumps(D, ensure_ascii=False, separators=(',', ':'))).replace('__LC__', json.dumps(vr['lincoln_center_campus']))
    if picks is not None: html = html.replace('__PICKS__', json.dumps(picks, ensure_ascii=False))
    return standalone(html)
def page():
    D = jl('events.json'); vr = jl('venue_rules.json'); PK = jl('picks.json')
    for x in D: x['g'] = canon(x['v'], vr['rules'])
    N = news_load()
    keys = {x['s'] + '|' + x['t'] + '|' + x['o'] for x in D}
    open('index.html', 'w', encoding='utf-8').write(build('page_template.html.txt', D, N, vr, PK))
    print('page:', len(D), 'events,', len(N), 'organization news articles,', sum(k in keys for k in PK), 'of', len(PK), "Steven's picks matched")
def friends():
    D = [x for x in jl('events.json') if not x.get('mo')]; vr = jl('venue_rules.json')
    for x in D: x['g'] = canon(x['v'], vr['rules'])
    N = news_load()
    os.makedirs('tonight', exist_ok=True)
    open('tonight/index.html', 'w', encoding='utf-8').write(build('friends_template.html.txt', D, N, vr))
    print('friends page:', len(D), 'events')
def canon_all():
    D = jl('events.json'); vr = jl('venue_rules.json')
    for x in D: x['g'] = canon(x['v'], vr['rules'])
    jd(D, 'events.json')
def check():
    D = jl('events.json'); jl('org_news.json'); jl('orgs.json'); jl('venue_rules.json'); jl('picks.json')
    bad = [x.get('t') for x in D if not all(k in x for k in ('k', 's', 'e', 't', 'o', 'v', 'c', 'q'))]
    if bad: sys.exit('events missing fields: ' + ', '.join(map(str, bad[:10])))
    print('check ok:', len(D), 'events')
def xlsx():
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    O = jl('orgs.json'); D = jl('events.json'); G = jl('gaps.json')
    F = "Arial"; hdr = Font(name=F, bold=True, color="FFFFFF"); hfill = PatternFill("solid", fgColor="1F3864")
    sec = Font(name=F, bold=True, size=12, color="1F3864"); sfill = PatternFill("solid", fgColor="D9E1F2")
    body = Font(name=F, size=10); link = Font(name=F, size=10, color="0563C1", underline="single")
    thin = Border(bottom=Side(style="thin", color="BFBFBF")); CAT = {"D": "Dance", "M": "Music", "T": "Theater", "O": "Opera"}
    wb = Workbook(); ws = wb.active; ws.title = "Websites by Quarter"
    ws.append(["Quarter", "Organization", "Website", "Note"])
    for c in ws[1]: c.font = hdr; c.fill = hfill
    for q, lab in O['quarters'].items():
        ws.append([lab]); r = ws.max_row
        for col in range(1, 5): ws.cell(r, col).fill = sfill
        ws.cell(r, 1).font = sec
        orgs = [o for o in O['organizations'] if o['quarter'] == q]
        for o in orgs:
            ws.append([q, o['name'], o['website'], o['note']]); r = ws.max_row
            for col in range(1, 5): ws.cell(r, col).font = body; ws.cell(r, col).border = thin
            ws.cell(r, 3).hyperlink = o['website']; ws.cell(r, 3).font = link
        ws.append([f"{len(orgs)} organizations"]); ws.cell(ws.max_row, 1).font = Font(name=F, italic=True, size=9)
    for col, w in zip("ABCD", [10, 46, 44, 58]): ws.column_dimensions[col].width = w
    ws.freeze_panes = "A2"
    # one row per show date (timed events on the same date/title/org merged, times joined)
    rows = {}
    for x in D:
        if x['k'] == 't':
            d = x['s'][:10]; tm = dt.datetime.fromisoformat(x['s']).strftime('%-I:%M %p'); key = (d, x['t'], x['o'])
            if key in rows: rows[key]['tm'].append(tm)
            else: rows[key] = dict(s=dt.date.fromisoformat(d), e=dt.date.fromisoformat(d), tm=[tm], x=x)
        else:
            e = dt.date.fromisoformat(x['e']) - dt.timedelta(days=1)
            rows[(x['s'], x['t'], x['o'], 'r')] = dict(s=dt.date.fromisoformat(x['s']), e=e, tm=[x['n'] or 'See ticket page'], x=x)
    R = sorted(rows.values(), key=lambda r: (r['s'], r['x']['o'], r['x']['t']))
    ps = wb.create_sheet("Performances by Week")
    ps.append(["Week", "First date", "Last date", "Start time(s)", "Organization", "Quarter", "Performance", "Type", "Venue", "Tickets"])
    for c in ps[1]: c.font = hdr; c.fill = hfill
    cur = None
    for r in R:
        w = r['s'] - dt.timedelta(days=r['s'].weekday())
        if w != cur:
            cur = w; end = w + dt.timedelta(days=6)
            lab = f"Week of {w:%a %b} {w.day} – {end:%a %b} {end.day}, {end.year}" if w.year == end.year else f"Week of {w:%a %b} {w.day}, {w.year} – {end:%a %b} {end.day}, {end.year}"
            ps.append([lab]); rr = ps.max_row
            for col in range(1, 11): ps.cell(rr, col).fill = sfill
            ps.cell(rr, 1).font = sec
        x = r['x']
        ps.append([f"{w:%m/%d}", r['s'], r['e'], "; ".join(r['tm']), x['o'], x['q'], x['t'], CAT[x['c']], x['v'], "Buy tickets" if x['u'] else ""]); rr = ps.max_row
        for col in range(1, 11): ps.cell(rr, col).font = body; ps.cell(rr, col).border = thin
        ps.cell(rr, 2).number_format = "ddd mmm d, yyyy"; ps.cell(rr, 3).number_format = "ddd mmm d, yyyy"
        if x['u']: ps.cell(rr, 10).hyperlink = x['u']; ps.cell(rr, 10).font = link
        for col in (4, 7): ps.cell(rr, col).alignment = Alignment(wrap_text=True, vertical="top")
    for col, w in zip("ABCDEFGHIJ", [8, 16, 16, 30, 34, 7, 56, 9, 36, 12]): ps.column_dimensions[col].width = w
    ps.freeze_panes = "A2"; ps.auto_filter.ref = f"A1:J{ps.max_row}"
    first = min(r['s'] for r in R); last = max(r['s'] for r in R)
    ps.append([]); ps.append([f"Covers {first:%B %-d, %Y} – {last:%B %-d, %Y}. Multi-day runs appear once, in the week they start; check Last date for the closing. Start times are as posted; \"See ticket page\" means the site shows times only in its ticketing calendar."])
    ps.cell(ps.max_row, 1).font = Font(name=F, italic=True, size=9)
    oq = {o['name']: o['quarter'] for o in O['organizations']}
    ns = wb.create_sheet("Gaps & Notes"); ns.append(["Organization", "Quarter", "Status", "Note"])
    for c in ns[1]: c.font = hdr; c.fill = hfill
    for g in G:
        ns.append([g['organization'], oq.get(g['organization'], ''), g['status'], g['note']])
        for col in range(1, 5): ns.cell(ns.max_row, col).font = body; ns.cell(ns.max_row, col).alignment = Alignment(wrap_text=True, vertical="top")
    for col, w in zip("ABCD", [42, 9, 30, 95]): ns.column_dimensions[col].width = w
    ns.freeze_panes = "A2"
    wb.save('FY2027_Org_Websites_and_Performances.xlsx'); print('xlsx:', len(R), 'rows')  # repository root; not committed (.gitignore)
if __name__ == '__main__':
    {'page': page, 'friends': friends, 'canon': canon_all, 'rotation': rotation, 'check': check, 'xlsx': xlsx}[sys.argv[1]]()
