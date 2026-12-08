import json, re, sys, copy
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import jpmc_data as M

src = open(os.path.join(HERE, 'user_v4.html'), encoding='utf-8').read()
U = json.loads(re.search(r'^\s*const DATA = (.*);\s*$', src, re.M).group(1))
D = copy.deepcopy(U)
mine = json.loads(json.dumps(M.DATA))

# ---- account section: keep my top-of-page layout and Stephen's reporting lines
acc_u = next(s for s in D['sections'] if s['id'] == 'account')
acc_m = next(s for s in mine['sections'] if s['id'] == 'account')
for k in ('top', 'nav', 'kicker', 'openerTitle', 'openerSub', 'columns'):
    acc_u[k] = acc_m[k]
# Sales/Engineering column ids and wording follow mine; user edits to people live in D['people']

acc_u['openerSub'] = 'Sales and Solutions Engineering for JPMC.'

# ---- Stephen: keep user's record (photo), add focus
D['people']['stephen-mccabe']['focus'] = 'Architecture'

# ---- CX: Stephen appears as the common thread in the Architects group
cx = next(s for s in D['sections'] if s['id'] == 'cx')
arch = next(g for c in cx['columns'] for g in c['groups'] if g['title'] == 'Architects')
if 'stephen-mccabe' not in arch['people']:
    arch['people'].insert(0, 'stephen-mccabe')
arch['note'] = 'Account architecture is the common thread with the account team'

# ---- Karen Williams and Natosha Lane were only in the Projects topic: list them with the project managers so search and A to Z find them
pm = next(g for c in cx['columns'] for g in c['groups'] if g['title'] == 'Program and project management')
for pid in ('karen-williams', 'natosha-lane'):
    if pid not in pm['people']:
        pm['people'].append(pid)

# ---- roles: Stephen as a cross-team contact
role = {
    'label': 'Account architecture',
    'person': 'stephen-mccabe',
    'remit': "Common thread between the account team and CX. Keeps the overall account architecture aligned across all technology towers, works with account leadership and each technology area's Sales Engineers and Architects, and helps set the current and future direction for the CX teams.",
}
items = D['roles']['items']
i = next(n for n, r in enumerate(items) if r['person'] == 'michael-spivey')
items.insert(i, role)

# ---- topics: SD-WAN placeholder, Stephen in the architecture topic
topics = D['portfolio']['topics']
mt = mine['portfolio']['topics']
sd = next(t for t in mt if t['id'] == 'sdwan')
pos = [t['id'] for t in mt].index('sdwan')
if not any(t['id'] == 'sdwan' for t in topics):
    topics.insert(min(pos, len(topics)), sd)
at = next(t for t in topics if t['id'] == 'architecture')
if 'stephen-mccabe' not in at['people']:
    at['people'].insert(0, 'stephen-mccabe')

# ---- common-thread banner
D['thread'] = {
    'id': 'thread',
    'person': 'stephen-mccabe',
    'label': 'Common thread across the account team and CX',
    'text': "Stephen keeps the account architecture consistent across every technology tower. He works with account leadership and each technology area's Sales Engineers and Architects, and helps set current and future direction for the CX teams.",
    'links': [{'label': 'See Stephen with the CX architects', 'href': '#sec-cx'}],
}

DATA = D
escalation = D['escalation']
people = D['people']
meta = D['meta']
