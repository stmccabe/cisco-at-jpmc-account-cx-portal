import base64, io, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from merge_data import DATA, escalation, people, meta
from PIL import Image

import os
W = os.path.dirname(os.path.abspath(__file__)) + '/'
OUT = sys.argv[1] if len(sys.argv) > 1 else W + '../index.html'

html = open(W + 'stripped.html', encoding='utf-8').read()

# ---------------------------------------------------------------- 1. swap the DATA line
m = re.search(r'^const DATA = .*;$', html, re.M)
assert m, 'DATA line not found'
data_json = json.dumps(DATA, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
html = html[:m.start()] + 'const DATA = @@DATA@@;' + html[m.end():]


def sub1(old, new, count=1):
    global html
    n = html.count(old)
    assert n == count, f'expected {count} match(es), found {n} for: {old[:90]!r}'
    html = html.replace(old, new)


# ---------------------------------------------------------------- 2. script patches
# membership: real levels
sub1("addMember(st.person, 'Escalation contact', `Level ${i + 2}`));",
     "addMember(st.person, 'Escalation contact', `Level ${st.level || i + 2}`));")

# escalation ladder: HTTS heading, Duty Manager level, grouped levels
sub1('Open a TAC case</b><span>${esc(E.tac.sub',
     '${esc(E.tac.heading || \'Open a TAC case\')}</b><span>${esc(E.tac.sub')
sub1("const steps = E.steps.filter(st => P[st.person]).map((st, i) => {\n      const p = P[st.person];",
     "const stepList = E.steps.filter(st => P[st.person]);\n    const steps = stepList.map((st, i) => {\n      const p = P[st.person], lvl = st.level || i + 2, cont = i > 0 && (stepList[i - 1].level || i + 1) === lvl;")
sub1('<div class="step reveal" style="--i:${i + 1}">\n        <span class="num" aria-hidden="true">${i + 2}</span>',
     '<div class="step reveal${cont ? \' cont\' : \'\'}" style="--i:${i + 1}">\n        <span class="num" aria-hidden="true">${cont ? \'\' : lvl}</span>')
sub1('Escalation level ${i + 2}: </span>${esc(p.name)}', 'Escalation level ${lvl}: </span>${esc(p.name)}')
sub1('<div class="rail"><i></i></div>${tac}${steps}</div>',
     '<div class="rail"><i></i></div>${tac}${E.duty ? `<div class="step reveal"><span class="num" aria-hidden="true">${E.duty.level}</span><div class="who static"><span class="p-icon">${ic(\'clock\')}</span><span class="who-t"><b><span class="sr-only">Level ${E.duty.level}: </span>${esc(E.duty.title)}</b><span>${esc(E.duty.text)}</span></span></div></div>` : \'\'}${steps}</div>')

# after-hours hint: HTTS wording and regions
sub1("call TAC: <a href=\"${esc(tac.href)}\">${esc(tac.text)}</a> (North America)${intl ? ` or <a href=\"${esc(intl.href)}\">${esc(intl.text)}</a> (international)` : ''}.",
     "call HTTS: <a href=\"${esc(tac.href)}\">${esc(tac.text)}</a> (US)${intl ? ` or <a href=\"${esc(intl.href)}\">${esc(intl.text)}</a> (${esc(intl.region || 'international')})` : ''}.")

# severity table: no response targets were given for JPMC, so the column drops away
sub1("const sev = H.severity.map((x, i) =>", "const hasTgt = H.severity.some(x => x.target);\n    const sev = H.severity.map((x, i) =>")
sub1('<td class="tgt">${esc(x.target)}</td></tr>`).join(\'\');', '${hasTgt ? `<td class="tgt">${esc(x.target)}</td>` : \'\'}</tr>`).join(\'\');')
sub1('\n          <h3>Severity and response targets</h3>\n          <table><thead><tr><th>Level</th><th>What it means</th><th>Response</th></tr></thead>',
     "\n          <h3>${hasTgt ? 'Severity and response targets' : 'Severity levels'}</h3>\n          <table><thead><tr><th>Level</th><th${hasTgt ? '' : ' style=\"text-align:left\"'}>What it means</th>${hasTgt ? '<th>Response</th>' : ''}</tr></thead>")
sub1('title="Cisco TAC plus the escalation contacts, in one file for your phone"', 'title="Cisco HTTS plus the escalation contacts, in one file for your phone"', 2)
sub1('title="A two-page summary: TAC, severity, escalation, key dates, and who to contact"', 'title="A two-page summary: HTTS, severity, escalation, and who to contact"')

# page blocks
sub1('sub: \'Our mission, vision, and commitments to ADP\'', 'sub: \'Our commitments to ADP\'')

# how we work: commitments only (no mission or vision were published for this account)
sub1("D.promise && D.promise.mission ? promiseHTML(D.promise) : ''", "D.promise && D.promise.commitments ? promiseHTML(D.promise) : ''")
sub1('''        <div class="pr-mv reveal">
          <div><div class="owner-label">Our mission</div><p class="pr-mission">${esc(M.mission)}</p></div>
          <div><div class="owner-label">Our vision</div><p class="pr-vision">${esc(M.vision)}</p></div>
        </div>''', '''        ${M.mission ? `<div class="pr-mv reveal">
          <div><div class="owner-label">Our mission</div><p class="pr-mission">${esc(M.mission)}</p></div>
          <div><div class="owner-label">Our vision</div><p class="pr-vision">${esc(M.vision)}</p></div>
        </div>` : ''}''')

# hero shortcuts and glance strip
sub1("['alert', 'Something down?', 'Open a TAC case, 24x7', '#sos', 'sos'],", "['alert', 'Something down?', 'Open a case with HTTS, 24x7', '#sos', 'sos'],")
sub1("['layers', 'What ADP has', 'Support, services, and key dates', '#services', ''],", "['users', 'Meet your Cisco team', 'Who is who, and who is working now', '#team', ''],")
sub1("const glanceFacts = () => {\n", "const glanceFacts = () => {\n    if (D.meta.glance) return D.meta.glance.map(g => [g.k, g.v, g.href]);\n")

# quick reference
sub1('<h2>Something down? Call Cisco TAC, 24x7</h2>\n        <div class="qr-tac">${tels.map(a => `<div><small>${esc(a.label)}</small>',
     '<h2>Something down? Call Cisco HTTS, 24x7</h2>\n        <div class="qr-tac">${tels.map(a => `<div><small>${esc(a.region || a.label)}</small>')
sub1('\n        <h3>Severity and response targets</h3>\n        <table><thead><tr><th>Level</th><th>What it means</th><th>Response</th></tr></thead><tbody>${(H.severity || []).map(x => `<tr><td><b>${esc(x.level)}</b></td><td>${esc(x.what)}</td><td>${esc(x.target)}</td></tr>`).join(\'\')}</tbody></table>',
     "\n        <h3>Severity levels</h3>\n        <table><thead><tr><th>Level</th><th>What it means</th></tr></thead><tbody>${(H.severity || []).map(x => `<tr><td><b>${esc(x.level)}</b></td><td>${esc(x.what)}</td></tr>`).join('')}</tbody></table>")
sub1("<tr><td>1</td><td><b>Open a TAC case</b>, online or by phone${tels[0] ? ` · ${esc(tels[0].text)}` : ''}. Needs more attention, day or night? Ask TAC for the duty manager.</td></tr>${E.steps.filter(st => P[st.person]).map((st, i) => `<tr><td>${i + 2}</td>",
     "<tr><td>1</td><td><b>${esc(E.tac.heading || 'Open a TAC case')}</b>, online or by phone${tels[0] ? ` · ${esc(tels[0].text)}` : ''}</td></tr>${E.duty ? `<tr><td>${E.duty.level}</td><td><b>${esc(E.duty.title)}</b>. ${esc(E.duty.text)}</td></tr>` : ''}${E.steps.filter(st => P[st.person]).map((st, i) => `<tr><td>${st.level || i + 2}</td>")
sub1('''        <h3>Key dates</h3>
        <table><thead><tr><th>Agreement</th><th>Term</th><th>Next True Forward</th></tr></thead><tbody>${eaRows}${vsRow}${otherRows}</tbody></table>''',
     '''        ${eaRows ? `<h3>Key dates</h3>
        <table><thead><tr><th>Agreement</th><th>Term</th><th>Next True Forward</th></tr></thead><tbody>${eaRows}${vsRow}${otherRows}</tbody></table>` : ((D.meta.meetings || []).length ? `<h3>Meetings</h3>
        <table><thead><tr><th>Meeting</th><th>When</th></tr></thead><tbody>${D.meta.meetings.map(x => `<tr><td><b>${esc(x.name)}</b></td><td>${esc(x.when)}</td></tr>`).join('')}</tbody></table>` : '')}''')
sub1("${E.steps.filter(st => P[st.person]).map((st, i) => `<tr><td>${st.level || i + 2}</td><td>${person(st.person, st.phone)}</td></tr>`).join('')}",
     "${(() => { const g = []; E.steps.filter(st => P[st.person]).forEach((st, i) => { const lv = st.level || i + 2, last = g[g.length - 1]; if (last && last.lv === lv) last.items.push(st); else g.push({ lv, items: [st] }); }); return g.map(x => `<tr><td>${x.lv}</td><td><div${x.items.length > 2 ? ' style=\"column-count:2;column-gap:14px\"' : ''}>${x.items.map(st => `<div style=\"break-inside:avoid;margin-bottom:3px\">${person(st.person, st.phone)}</div>`).join('')}</div></td></tr>`).join(''); })()}")
sub1('title="A two-page summary: HTTS, severity, escalation, and who to contact"', 'title="A short printable summary: HTTS, severity, escalation, and who to contact"')
sub1("        ${E.sub ? `<p>${esc(E.sub)}</p>` : ''}\n        ${(E.notes || []).map(", "        ${(E.notes || []).map(")
sub1("        ${(E.notes || []).map(n => `<p><b>${esc(n.title)}.</b>", "        ${(E.notes || []).slice(0, 2).map(n => `<p><b>${esc(n.title)}.</b>")
sub1(": ((D.meta.meetings || []).length ? `<h3>Meetings</h3>", ": (false ? `<h3>Meetings</h3>")
sub1('<span class="l-short" aria-hidden="true">TAC</span>', '<span class="l-short" aria-hidden="true">HTTS</span>')
sub1('title="Something down? Open a TAC case"', 'title="Something down? Open a case with HTTS"')
sub1("'Cisco TAC and the escalation contacts, one file for your phone'", "'Cisco HTTS and the escalation contacts, one file for your phone'")
sub1("'Two pages: TAC, severity, escalation, key dates, who to contact'", "'Two pages: HTTS, severity, escalation, who to contact'")
sub1('Call TAC ${esc(tac.text)}', 'Call HTTS ${esc(tac.text)}')

# ---- account team on top, account-architecture block, SD-WAN placeholder
sub1("function renderStandard(s) {", "function renderStandard(s, noHead) {")
sub1("return head(s, countPeople(ids)) + cols.map(c => `", "return (noHead ? '' : head(s, countPeople(ids))) + cols.map(c => `")
ARCH_JS = r"""function threadHTML(T) {
    if (!T || !P[T.person]) return '';
    const me = P[T.person];
    const links = (T.links || []).map(l => `<a class="pill" href="${esc(l.href)}">${esc(l.label)}</a>`).join('');
    return `<aside class="thread reveal" id="${esc(T.id || 'thread')}" aria-label="${esc(me.title)}">
      <button class="thread-person" type="button" data-id="${T.person}" aria-haspopup="dialog" aria-label="${esc(me.name)}, ${esc(me.title)}. Open profile">${avatar(T.person)}<span class="an-t"><span class="c-name">${esc(me.name)}</span><span class="c-title">${esc(me.title)}</span></span></button>
      <div class="thread-text"><b>${esc(T.label)}</b><p>${esc(T.text)}</p>${links ? `<div class="thread-links">${links}</div>` : ''}</div>
    </aside>`;
  }

  function renderAccount(s) {
    const n = countPeople(sectionIds(s));
    return `<section class="section" id="account-team" data-nav="Account team">
      ${opener('account-team', { kicker: s.kicker || 'Your account team', title: s.openerTitle || s.title, sub: s.openerSub }, `<span class="badge">${plural(n, 'person').replace('persons', 'people')}</span>`)}
      <div class="subsection" id="sec-${esc(s.id)}">${renderStandard(s, true)}</div>
      ${threadHTML(D.thread)}
    </section>`;
  }

  function renderPillars(s) {"""
sub1("function renderPillars(s) {", ARCH_JS)
sub1("const teamInner = D.sections.map(s =>", "const acctSec = D.sections.find(s => s.top);\n  const teamInner = D.sections.filter(s => !s.top).map(s =>")
sub1("main.innerHTML = renderHelp() + renderStart()", "main.innerHTML = (acctSec ? renderAccount(acctSec) : '') + renderHelp() + renderStart()")
sub1("...D.sections.map(s => ({ sec: 'team', id: 'sec-' + s.id, nav: s.nav || s.title })),",
     "...D.sections.map(s => ({ sec: s.top ? 'account-team' : 'team', id: 'sec-' + s.id, nav: s.nav || s.title })),\n    D.thread && { sec: 'account-team', id: D.thread.id || 'thread', nav: 'Architecture', title: D.thread.label, sub: 'Business Solutions Architect', keys: 'architecture architect account towers common thread stephen mccabe bsa business solutions architect' },")
sub1('<div class="crows">${t.people.map((id, i) => contactRow(', '${t.placeholder ? `<p class="tp-placeholder"><span class="ph-tag">Placeholder</span>${esc(t.placeholderNote || \'Contacts to be added.\')}</p>` : \'\'}\n      <div class="crows">${t.people.map((id, i) => contactRow(')
sub1('</style>', """.thread { --accent: var(--sky); display: flex; align-items: center; gap: 18px; flex-wrap: wrap; margin: 18px 0 0; padding: 14px 18px; background: var(--surface-2); border: 1px solid var(--line); border-left: 4px solid var(--sky); border-radius: var(--radius-md); }
.thread-person { display: flex; align-items: center; gap: 12px; min-width: 0; padding: 4px; text-align: left; font: inherit; color: inherit; cursor: pointer; background: none; border: 0; border-radius: var(--radius-sm); }
.thread-person:hover .c-name { text-decoration: underline; }
.thread-person .avatar { width: 52px; height: 52px; flex: none; }
.thread-person .avatar .initials { font-size: 17px; }
.thread-person .c-name { margin-top: 0; }
.an-t { display: flex; flex-direction: column; min-width: 0; }
.thread-text { flex: 1 1 320px; min-width: 0; font-size: var(--fs-sm); color: var(--ink-2); }
.thread-text b { display: block; font-size: var(--fs-micro); letter-spacing: .08em; text-transform: uppercase; color: var(--ink-3); }
.thread-text p { margin: 4px 0 0; line-height: 1.45; }
.thread-links { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
.thread-person:focus-visible { outline: 3px solid var(--sky); outline-offset: 2px; }
.tp-placeholder { display: flex; flex-wrap: wrap; align-items: baseline; gap: 8px 10px; margin: 0 0 12px; padding: 10px 14px; font-size: var(--fs-sm); line-height: 1.45; color: var(--ink-2); background: var(--surface-2); border: 1px dashed var(--line); border-radius: var(--radius-sm); }
.tp-placeholder .ph-tag { font-size: var(--fs-micro); font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: var(--orange-ink); }
</style>""", 1)

# ---- dotted-line groups in the org trees
sub1('<div class="group reveal${g.badge ? \' is-lead\' : \'\'}"${g.tier ? ` data-tier="${g.tier}"` : \'\'}>', '<div class="group reveal${g.badge ? \' is-lead\' : \'\'}"${g.tier ? ` data-tier="${g.tier}"` : \'\'}${g.dotted ? \' data-line="dotted"\' : \'\'}>')
sub1('<path class="tl" d="${d}" pathLength="1"', '<path class="tl${kids[i].dataset.line === \'dotted\' ? \' dot\' : \'\'}" d="${d}" pathLength="1"')
sub1('</style>', """.tree-lines .tl.dot { stroke-dasharray: .004 .013; stroke-dashoffset: 0; stroke-width: 3; opacity: 0; }
.tree.drawn .tree-lines .tl.dot { animation: dotin .8s var(--ease) forwards; animation-delay: var(--d, 0s); }
@keyframes dotin { to { opacity: 1; } }
.tree.stacked .tier2 > .group[data-line="dotted"]::before { width: 0; background: none; border-left: 3px dotted color-mix(in srgb, var(--accent) 70%, transparent); }
</style>""", 1)
sub1('Are you set up? See the Setup checklist and TAC setup in the full guide.', 'The full guide has every contact and the escalation path.')

# ---- user's edits (v4): footer credits, Webex handling, per-topic titles
sub1('<div class="foot-fix"></div></div>', '<br><span class="foot-credit">Created by Stephen McCabe</span><br><span class="foot-credit">Modified by Bill Davis</span><div class="foot-fix"></div></div>')
sub1('.foot .logos .adp { height: 18px; }', '.foot-credit { font-size: var(--fs-base); font-weight: 700; }\n.foot .logos .adp { height: 18px; }')
sub1("const webexHref = email => 'webexteams://im?email=' + encodeURIComponent(email);", "const webexHref = email => 'webexteams://im?email=' + email;")
sub1('${p.email ? `<a class="ibtn" href="${webexHref(p.email)}"', '${p.email && !p.distribution ? `<a class="ibtn" href="${webexHref(p.email)}"')
sub1('${p.email ? `<a class="m-btn" href="${webexHref(p.email)}"', '${p.email && !p.distribution ? `<a class="m-btn" href="${webexHref(p.email)}"')
sub1('aria-label="${esc(p.name)}, ${esc(p.title)}${opts.buy ? \', for buying questions\' : \'\'}. Open profile">', 'aria-label="${esc(p.name)}, ${esc(opts.title || p.title)}${opts.buy ? \', for buying questions\' : \'\'}. Open profile">')
sub1('</b><span class="t">${esc(p.title)}</span>${tzTag(id, \'r-tz\')}</span>', '</b><span class="t">${esc(opts.title || p.title)}</span>${tzTag(id, \'r-tz\')}</span>')
sub1("contactRow(id, { lead: i === 0, buy: (t.buy || []).includes(id) })", "contactRow(id, { lead: i === 0, buy: (t.buy || []).includes(id), title: (t.titles || {})[id] })")

# placeholder topics stay out of the printed quick reference
sub1("<tbody>${(PF.topics || []).map(t => { const ids = t.people.filter(id => P[id] && !P[id].vacant), buy", "<tbody>${(PF.topics || []).filter(t => !t.placeholder).map(t => { const ids = t.people.filter(id => P[id] && !P[id].vacant), buy")

# storage keys
sub1("'cisco-adp-orgchart-theme'", "'cisco-jpmc-theme'", 2)
sub1("'cisco-adp-checklist'", "'cisco-jpmc-checklist'")

# vCards and on-call kit
sub1("'Toll-free (North America)' : 'International direct dial'}", "'Toll-free (North America)' : 'International direct dial'}")
sub1("X-ABLabel:${a.primary ? 'Toll-free (North America)' : 'International direct dial'}", "X-ABLabel:${a.region || (a.primary ? 'Toll-free (North America)' : 'International direct dial')}")
sub1("'N:;Cisco TAC;;;', 'FN:Cisco TAC', 'ORG:Cisco', 'TITLE:Technical Assistance Center (24x7)'", "'N:;Cisco HTTS;;;', 'FN:Cisco HTTS', 'ORG:Cisco', 'TITLE:High Touch Technical Services (24x7)'")
sub1("Escalation level ${i + 2}. ${E.sub", "Escalation level ${st.level || i + 2}. ${E.sub")
sub1('On-call kit saved: Cisco TAC and', 'On-call kit saved: Cisco HTTS and')

# ---------------------------------------------------------------- 3. page chrome
intro_esc = meta['intro'].replace('&', '&amp;').replace("'", '&#x27;')
old_intro = "Everything ADP needs from Cisco in one place: who to call, what you&#x27;re covered for, and how it all works. Search for anyone, or start with what you need."
sub1(old_intro, intro_esc, 2)
sub1('.lockup .adp-tile img { height: 22px; width: auto; }', '.lockup .adp-tile img { height: 30px; width: auto; display: block; }')
sub1('.lockup .adp-tile img { height: 18px; }', '.lockup .adp-tile img { height: 26px; }')
sub1('.foot .logos .adp { height: 18px; }', '.foot .logos .adp { height: 32px; background: #fff; border-radius: 8px; padding: 3px; }')
sub1('</style>', '''.p-row .initials { display: grid; place-items: center; font-weight: 800; font-size: 15px; color: var(--sky-ink); background: var(--surface-3); }
.step.cont .num { font-size: 0; background: none; box-shadow: none; }
.step.cont .num::after { content: ""; width: 12px; height: 12px; border-radius: 50%; background: var(--navy-700); }
:root[data-theme="dark"] .step.cont .num::after { background: var(--sky); }
</style>''', 1)

# no-JS fallback
def tel(n):
    return 'tel:+' + re.sub(r'\D', '', n)
tac = escalation['tac']
nojs = ['<main class="wrap" id="main"><section class="nojs" id="sos"><h2>Something down? Call Cisco HTTS, 24x7</h2><ul>']
for l in tac['lines']:
    nojs.append(f'<li>{l["label"]}: <a href="{l["href"]}">{l["text"]}</a></li>')
nojs.append('</ul><h3>Service Escalation Path</h3>')
nojs.append(f'<p>{escalation["sub"]}</p>')
nojs.append('<ol>')
nojs.append(f'<li>Level 1: open a case with HTTS, online or by phone. {tac["sub"]}</li>')
nojs.append(f'<li>Level {escalation["duty"]["level"]}: <b>{escalation["duty"]["title"]}</b>. {escalation["duty"]["text"]}</li>')
for st in escalation['steps']:
    p = people[st['person']]
    em = f' · <a href="mailto:{p["email"]}">{p["email"]}</a>' if p.get('email') else ''
    nojs.append(f'<li>Level {st["level"]}: <b>{p["name"]}</b>, {st["title"]} · <a href="{tel(st["phone"])}">{st["phone"]}</a>{em}</li>')
nojs.append('</ol><p><b>This is a short summary.</b> Open this file in Safari, Chrome, or Edge for the full guide: your Cisco team, who to contact for each need, and how to get help.</p></section></main>')
mm = re.search(r'<main class="wrap" id="main">.*?</main>', html, re.S)
assert mm
html = html[:mm.start()] + ''.join(nojs).replace("'", '&#x27;') + html[mm.end():]

# ---------------------------------------------------------------- 4. names: ADP -> JPMC (before assets go in, so base64 is never touched)
html = html.replace('ADP', 'JPMC')
sub1('<span class="adp-tile"><img src="data:image/png;base64,@@ASSET2@@" alt="JPMC"></span>',
     '<span class="adp-tile"><img src="data:image/png;base64,@@LOGO@@" alt="JPMorganChase"></span>')
sub1('<img class="adp" src="data:image/png;base64,@@ASSET5@@" alt="JPMC">',
     '<img class="adp" src="data:image/png;base64,@@LOGO@@" alt="JPMorganChase">')

# ---------------------------------------------------------------- 5. assets
ASSETS = json.load(open(W + 'assets.json'))
for n in (0, 1, 3, 4):
    html = html.replace(f'@@ASSET{n}@@', ASSETS[str(n)])

im = Image.open(W + 'logo.jpg').convert('RGB')
g = im.convert('L').point(lambda v: 255 if v < 235 else 0)
box = g.getbbox()
pad = 6
box = (box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad)
im = im.crop(box)
# white background -> transparent, keeping the logo blue
blue = im.getpixel((im.width // 2 - 150, im.height // 2 - 150))
R, G, B = im.split()
r0 = blue[0]
alpha = R.point(lambda v: max(0, min(255, int((255 - v) * 255 / (255 - r0)))))
out = Image.new('RGBA', im.size, blue + (0,))
out.putalpha(alpha)
out = out.resize((200, int(200 * im.height / im.width)), Image.LANCZOS)
buf = io.BytesIO(); out.save(buf, 'PNG', optimize=True)
html = html.replace('@@LOGO@@', base64.b64encode(buf.getvalue()).decode())

html = html.replace('@@DATA@@', data_json)
assert '@@' not in html, re.findall(r'@@\w+@@', html)[:5]
stripped_b64 = re.sub(r'base64,[A-Za-z0-9+/=]+', 'base64,X', html)
left = [(mo.start(), stripped_b64[max(0, mo.start() - 50):mo.start() + 50]) for mo in re.finditer(r'ADP', stripped_b64)]
print('leftover ADP (outside assets):', left[:5])
open(OUT, 'w', encoding='utf-8').write(html)
print('wrote', OUT, len(html) // 1024, 'KB; logo blue', blue)
