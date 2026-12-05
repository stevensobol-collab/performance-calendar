# Performance Calendar - rebuild tools (website edition, Dec 5, 2026).
# The calendar is published on GitHub Pages from this repository. Run from the repository root.
#   python3 tools.py page     -> index.html (main calendar, standalone web page) from data/
#   python3 tools.py friends  -> tonight/index.html (friends' page "What to do tonight?")
#   python3 tools.py canon    -> recompute the venue group "g" for every event in data/events.json
#   python3 tools.py rotation -> print today's organization-news rotation group (1 of 7) and the daily big-institution sweep
#   python3 tools.py check    -> sanity checks (JSON parses, every event has the needed fields)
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
if __name__ == '__main__':
    {'page': page, 'friends': friends, 'canon': canon_all, 'rotation': rotation, 'check': check}[sys.argv[1]]()
