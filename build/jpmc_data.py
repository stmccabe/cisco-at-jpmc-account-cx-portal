# JPMC portal content. Sources: JPMC-Account-Team-CustomerMap_10.21.26.pptx (account team),
# Cisco Ops Escalation Guide.pdf (Oct 22 2026), MASTER Cisco - All Cx Org Charts.pptx (Oct 2026),
# JPMorganChase SharePoint Ops homepage. Contact details only where a source gives them.
import json

ET, CT, IST, SGT = 'America/New_York', 'America/Chicago', 'Asia/Kolkata', 'Asia/Singapore'
people = {}


def person(pid, name, title, email=None, phones=(), tz=None, **extra):
    p = {'name': name, 'title': title}
    if email:
        p['email'] = email
    if phones:
        p['phones'] = [{'label': l, 'number': n} for l, n in phones]
    if tz:
        p['timezone'] = tz
    p.update(extra)
    people[pid] = p


M, O = 'Mobile', 'Office'

# ---- Account team: Sales and Engineering
person('sierra-tokanel', 'Sierra Tokanel', 'Client Director', 'stokanel@cisco.com', [(M, '+1 770 375 7793'), (O, '+1 919 392 0689')])
person('toby-livingston', 'Toby Livingston', 'Global Account Executive')
person('dan-olson', 'Dan Olson', 'Global Account Executive')
person('frank-kauffman', 'Frank Kauffman', 'Account Executive, Services')
person('mat-rawson', 'Mat Rawson', 'Global Account Executive, CGEM EMEA')
person('ivy-chen', 'Ivy Chen', 'Global Account Executive, CGEM EMEA')
person('michael-spivey', 'Michael Spivey', 'Leader, Solutions Engineering')
person('praveen-chintala', 'Praveen Chintala', 'Leader, Solutions Engineering')
person('jurgen-baucke', 'Jurgen Baucke', 'Solutions Engineer')
person('leo-lorenzo', 'Leo Lorenzo', 'Solutions Engineer')
person('stephen-mccabe', 'Stephen McCabe', 'Business Solutions Architect', 'stmccabe@cisco.com', ciscoTitle='Solutions Engineer', focus='Architecture')
person('karl-metzelaar', 'Karl Metzelaar', 'Solutions Architect')

# ---- CX leadership and delivery
person('moshe-roznitsky', 'Moshe Roznitsky', 'Director, Customer Experience', 'mroznits@cisco.com', [(M, '+1 201 693 8119'), (O, '+1 212 714 4264')])
person('robin-owens', 'Robin Owens', 'Service Delivery Lead', 'robiowen@cisco.com', [(M, '+1 614 496 4966'), (O, '+1 614 718 2794')])
person('syed-ali', 'Syed Ali', 'Customer Delivery Lead, US Operations', 'sali3@cisco.com', [(M, '+1 732 763 4217'), (O, '+1 732 452 5501')], ET)
person('ven-krishnamoorthy', 'Ven Krishnamoorthy', 'Delivery Manager, APAC Operations', 'vekrish2@cisco.com', [(M, '+65 9731 8154'), (O, '+65 6216 6293')], SGT)
person('emily-reeves', 'Emily Reeves', 'PMO Delivery Lead', 'emreeves@cisco.com', [(M, '+1 919 880 7285'), (O, '+1 919 392 4780')])
person('bill-davis', 'Bill Davis', 'Service Delivery Manager, SNS and ANS (DMZ and BP)', 'billdav@cisco.com', [(M, '+1 919 886 3936'), (O, '+1 919 574 5945')])
person('brittney-vincent', 'Brittney Vincent', 'Service Delivery Manager, ENS and Wireless', 'brityson@cisco.com', [(M, '+1 919 392 4189')])
person('kari-morrison', 'Kari Morrison', 'Service Delivery Manager, Collaboration and Security', 'karimorr@cisco.com', [(M, '+1 512 809 6731'), (O, '+1 512 378 7367')])
person('ellen-mincey', 'Ellen Mincey', 'Project Manager, SNS', 'emincey@cisco.com', [(M, '+1 828 238 5728')])
person('tanisha-dozier', 'Tanisha Dozier', 'Project Manager, ENS and Wireless', 'tasingle@cisco.com', [(M, '+1 919 392 0044')])
person('veronica-griffin', 'Veronica Griffin', 'Project Manager, ANS (BP and DMZ) and Security', 'vegriffi@cisco.com', [(M, '+1 919 348 8570')])
for pid, n in [('kevin-klenk', 'Kevin Klenk'), ('doug-mohr', 'Doug Mohr'), ('isaac-bullman', 'Isaac Bullman'), ('phil-connell', 'Phil Connell'),
               ('josh-morrisette', 'Josh Morrisette'), ('bradley-rose', 'Bradley Rose'), ('delisa-dupree', "De'Lisa Dupree"), ('chris-sauby', 'Chris Sauby')]:
    person(pid, n, 'Project Manager')
person('rob-rengel', 'Rob Rengel', 'Asset Manager')

# ---- Operations: HTTS operations managers and high touch engineers
person('sam-okonski', 'Sam Okonski', 'High Touch Operations Manager (HTOM)', 'saokonsk@cisco.com', [(M, '+1 281 782 7100'), (O, '+1 512 378 1743')], ET)
person('swetha-koganti', 'Swetha Koganti', 'High Touch Operations Manager (HTOM)', 'nkoganti@cisco.com', [(M, '+1 469 255 0072')], ET)
person('ankita-kanyal', 'Ankita Kanyal', 'High Touch Operations Manager (HTOM)', 'akanyal@cisco.com', [(M, '+1 972 204 8402')], CT)
person('taylor-furr', 'Taylor Furr', 'High Touch Operations Manager (HTOM)', 'tafurr@cisco.com', [(M, '+1 919 574 0332')], ET)
person('naveed-niyamathulla', 'Naveed Niyamathulla', 'High Touch Operations Manager (HTOM), APAC', 'nniyamat@cisco.com', [(M, '+91 98411 19730'), (O, '+91 44 4390 1097')], IST)
person('abhishek-dey', 'Abhishek Dey', 'High Touch Operations Manager (HTOM), APAC', 'abhdey@cisco.com', [(M, '+91 99589 88556'), (O, '+91 80 4429 4550')], IST)
person('krithika-nakshatri', 'Krithika Nakshatri', 'High Touch Operations Manager (HTOM), APAC', tz=IST)
person('lawrance-prabhu', 'Lawrance Prabhu', 'HTTS Delivery Leader, APAC')
person('naveen-venkateshaiah', 'Naveen Venkateshaiah', 'High Touch Engineer (HTE), Data Center', 'navevenk@cisco.com', [(M, '+1 919 434 3420'), (O, '+1 408 435 6183')], ET)
person('zack-woolard', 'Zack Woolard', 'High Touch Engineer (HTE), Data Center', 'zwoolard@cisco.com', [(M, '+1 984 216 5974')], ET)
person('biswadeep-saha', 'Biswadeep Saha', 'High Touch Engineer (HTE), Route Switch, APAC', 'bissaha@cisco.com', [(M, '+91 99100 13898'), (O, '+1 408 434 5703')], IST)
person('muhammad-hussain', 'Muhammad Hussain', 'High Touch Engineer (HTE), Route Switch')
person('lokeshwari-jayachandran', 'Lokeshwari Jayachandran', 'High Touch Engineer (HTE)')

# ---- Architects and engineers
person('adam-ledford', 'Adam Ledford', 'Data Center Architect')
person('ben-parrish', 'Ben Parrish', 'Delivery Architect')
person('mani-srinivasan', 'Mani Srinivasan', 'Security Architect')
person('andrew-lythgoe', 'Andrew Lythgoe', 'Collaboration Architect')
person('deepika-manem', 'Deepika Manem', 'Network Engineer, Data Center and Compute')
person('silpa-cherravuru', 'Silpa Cherravuru', 'Network Engineer, Data Center')
person('akvilina-akstinaite', 'Akvilina Akstinaite', 'Network Engineer, EMEA')
person('aru-muthaiah', 'Aru Muthaiah', 'Network Engineer, Data Center, APAC')
person('jorge-gomez-velasquez', 'Jorge Gomez Velasquez', 'Network Engineer, Automation')
person('aleksandra-wicek-zurek', 'Aleksandra Wicek-Żurek', 'Network Engineer, Automation')
person('tomas-kozon', 'Tomas Kozon', 'Network Engineer, Automation')
person('piotr-lison', 'Piotr Lison', 'Network Engineer, Automation')
person('davide-dambra', "Davide D'Ambra", 'WAN Network Engineer')
person('bo-huang', 'Bo Huang', 'WAN Network Engineer')
person('omar-garcia-ramirez', 'Omar Garcia Ramirez', 'WAN Network Engineer', lastName='Garcia Ramirez')
person('pong-tin', 'Pong Tin', 'Network Engineer, APAC')
person('luis-avalos', 'Luis Avalos', 'Campus Network Engineer (Corporate and Retail)')
person('raul-maltos', 'Raul Maltos', 'Campus Network Engineer, Business Partner')
person('tanner-richey', 'Tanner Richey', 'Wireless Network Engineer')
person('georges-lauture', 'Georges Lauture', 'Wireless Network Engineer')
person('rick-maus', 'Rick Maus', 'Wireless Network Engineer')
person('sairam-jonagadla-rajendra', 'Sairam Jonagadla Rajendra', 'Wireless Network Engineer', lastName='Jonagadla Rajendra')
person('saravanan-manoharan', 'Saravanan Manoharan', 'Network Consulting Engineer, ISE')
person('alberto-arriaga', 'Alberto Arriaga', 'Network Consulting Engineer, VPN')
person('joel-garcia', 'Joel Garcia', 'Network Consulting Engineer, VPN')
person('miguel-villarreal-de-la-cruz', 'Miguel Villarreal De La Cruz', 'Network Consulting Engineer, VPN', lastName='Villarreal De La Cruz')
person('jason-dixon', 'Jason Dixon', 'Network Consulting Engineer, VPN')
person('rick-smithart', 'Rick Smithart', 'Network Consulting Engineer, Email (CES)')
person('juan-velasquez', 'Juan Velasquez', 'Security Solutions Engineer')
person('jay-delamar', 'Jay Delamar', 'Network Engineer, Collaboration')
person('tim-kubiak', 'Tim Kubiak', 'Network Engineer, Collaboration')
person('jyoti-dugar', 'Jyoti Dugar', 'Network Engineer, Collaboration, APAC')

# ------------------------------------------------------------------ sections
sections = [
    {'id': 'account', 'top': True, 'nav': 'Sales and Engineering', 'kicker': 'Your account team', 'title': 'Cisco JPMC Account Team (Sales and Engineering)', 'openerTitle': 'Cisco JPMC Account Team', 'openerSub': 'Sales and Solutions Engineering for JPMC, and how account architecture connects them.', 'columns': [
        {'id': 'sales', 'title': 'Sales', 'accent': 'blue', 'subtitle': "Account management for JPMC, led by the Client Director.", 'layout': 'tree', 'groups': [
            {'title': 'Account leadership', 'tier': 1, 'badge': 'Client Director', 'note': 'Leads the Cisco account team for JPMC', 'people': ['sierra-tokanel']},
            {'title': 'Global Account Executives', 'tier': 2, 'people': ['toby-livingston', 'dan-olson']},
            {'title': 'CGEM account team', 'tier': 2, 'people': ['mat-rawson', 'ivy-chen']},
            {'title': 'Services sales', 'tier': 2, 'people': ['frank-kauffman']},
            {'title': 'Technology Architecture', 'tier': 2, 'dotted': True, 'note': 'Dotted line to Sierra Tokanel', 'people': ['stephen-mccabe']},
        ]},
        {'id': 'engineering', 'title': 'Engineering', 'accent': 'green', 'layout': 'tree', 'groups': [
            {'title': 'Solutions Engineering for JPMC', 'tier': 1, 'badge': 'SE leads', 'people': ['michael-spivey', 'praveen-chintala']},
            {'title': 'Technology Architecture', 'tier': 2, 'note': 'Direct line to Michael Spivey', 'people': ['stephen-mccabe']},
            {'title': 'Solutions Engineers and Architects', 'tier': 2, 'people': ['jurgen-baucke', 'leo-lorenzo', 'karl-metzelaar']},
        ]},
    ]},
    {'id': 'cx', 'nav': 'CX and Delivery', 'title': 'Cisco Customer Experience and Services Team', 'columns': [
        {'id': 'delivery', 'title': 'Leadership and delivery', 'accent': 'green', 'groups': [
            {'title': 'Leadership', 'badge': 'CX leads', 'note': 'Customer Experience and Services delivery for JPMC', 'people': ['moshe-roznitsky', 'robin-owens']},
            {'title': 'Operations leadership', 'people': ['syed-ali', 'ven-krishnamoorthy'], 'newRow': True},
            {'title': 'Service Delivery Managers', 'people': ['bill-davis', 'brittney-vincent', 'kari-morrison']},
            {'title': 'Program and project management', 'people': ['emily-reeves', 'ellen-mincey', 'tanisha-dozier', 'veronica-griffin', 'kari-morrison-pm-placeholder'], 'newRow': True},
            {'title': 'Architects', 'people': ['adam-ledford', 'ben-parrish', 'mani-srinivasan', 'andrew-lythgoe']},
            {'title': 'Assets', 'people': ['rob-rengel']},
        ]},
        {'id': 'ops', 'title': 'Operations (HTTS)', 'accent': 'blue', 'subtitle': 'High Touch Technical Services: the team that works JPMC cases and incidents, with coverage in the US, India and Singapore.', 'groups': [
            {'title': 'Operations leads (HTOMs), US', 'people': ['sam-okonski', 'swetha-koganti', 'ankita-kanyal', 'taylor-furr']},
            {'title': 'Operations leads (HTOMs), APAC', 'people': ['naveed-niyamathulla', 'abhishek-dey', 'krithika-nakshatri'], 'newRow': True},
            {'title': 'Tech leads (HTEs)', 'people': ['naveen-venkateshaiah', 'zack-woolard', 'biswadeep-saha', 'muhammad-hussain', 'lokeshwari-jayachandran']},
            {'title': 'APAC HTTS cell', 'people': ['lawrance-prabhu'], 'newRow': True},
        ]},
    ]},
    {'id': 'towers', 'nav': 'Technology Teams', 'title': 'Delivery Teams by Technology', 'layout': 'pillars', 'groups': [
        {'title': 'Data Center (SNS)', 'icon': 'server', 'people': ['bill-davis', 'adam-ledford', 'deepika-manem', 'silpa-cherravuru', 'aru-muthaiah', 'akvilina-akstinaite', 'ellen-mincey']},
        {'title': 'Core and WAN (SNS)', 'icon': 'network', 'people': ['bill-davis', 'ben-parrish', 'davide-dambra', 'bo-huang', 'omar-garcia-ramirez', 'pong-tin', 'ellen-mincey']},
        {'title': 'Campus and Retail (ENS)', 'icon': 'route', 'people': ['brittney-vincent', 'ben-parrish', 'luis-avalos', 'raul-maltos', 'bo-huang', 'tanisha-dozier']},
        {'title': 'Wireless (ENS)', 'icon': 'wifi', 'people': ['brittney-vincent', 'tanner-richey', 'georges-lauture', 'rick-maus', 'sairam-jonagadla-rajendra', 'tanisha-dozier']},
        {'title': 'Security (ANS)', 'icon': 'shield', 'people': ['kari-morrison', 'brittney-vincent', 'mani-srinivasan', 'saravanan-manoharan', 'alberto-arriaga', 'joel-garcia', 'miguel-villarreal-de-la-cruz', 'jason-dixon', 'rick-smithart', 'juan-velasquez', 'delisa-dupree', 'veronica-griffin']},
        {'title': 'Business Partner and DMZ (ANS)', 'icon': 'globe', 'people': ['bill-davis', 'adam-ledford', 'raul-maltos', 'pong-tin', 'veronica-griffin']},
        {'title': 'Collaboration', 'icon': 'chat', 'people': ['kari-morrison', 'andrew-lythgoe', 'jay-delamar', 'tim-kubiak', 'jyoti-dugar', 'chris-sauby']},
    ]},
]
# Kari Morrison is a Service Delivery Manager per the Oct 22 guide, so she is not in the PM group
sections[1]['columns'][0]['groups'][3]['people'].remove('kari-morrison-pm-placeholder')
for pid in ['kevin-klenk', 'doug-mohr', 'isaac-bullman', 'phil-connell', 'josh-morrisette', 'bradley-rose', 'delisa-dupree', 'chris-sauby']:
    sections[1]['columns'][0]['groups'][3]['people'].append(pid)

# ------------------------------------------------------------------ roles
roles = {'title': 'Who owns what', 'sub': 'Your main Cisco contact for each part of how we work with JPMC.', 'items': [
    {'label': 'Account leadership', 'person': 'sierra-tokanel', 'lead': 'Account lead',
     'remit': "Cisco's Client Director for JPMC. Your senior contact for the overall Cisco relationship, working with the Global Account Executives and the Solutions Engineering leaders."},
    {'label': 'CX leadership', 'person': 'moshe-roznitsky', 'lead': 'CX lead',
     'remit': "Director, Customer Experience for JPMC. Leads the Customer Experience and Services delivery organization: service delivery, operations and program management."},
    {'label': 'Service delivery', 'person': 'robin-owens',
     'remit': "Leads Services delivery for JPMC, including the Service Delivery Managers, architects, consulting engineers and project managers who work in your environment."},
    {'label': 'Operations (US)', 'person': 'syed-ali',
     'remit': "Leads US Operations for JPMC and owns the Operations Escalation Guide. Works with the HTOMs who follow your cases and incidents. Operations team mailbox: jpmc-global-ops@cisco.com."},
    {'label': 'Operations (APAC)', 'person': 'ven-krishnamoorthy',
     'remit': "Delivery Manager for APAC Operations, based in Singapore. Works with the APAC HTOMs and engineers who cover JPMC outside US hours."},
    {'label': 'Core WAN, data center, BP and DMZ', 'person': 'bill-davis',
     'remit': "Service Delivery Manager for the SNS technologies (data center and core WAN) and the ANS business partner and DMZ networks."},
    {'label': 'Campus, retail and wireless', 'person': 'brittney-vincent',
     'remit': "Service Delivery Manager for the ENS technologies: campus, retail and wireless."},
    {'label': 'Collaboration and security', 'person': 'kari-morrison',
     'remit': "Service Delivery Manager for collaboration and security."},
    {'label': 'Program management', 'person': 'emily-reeves',
     'remit': "PMO Delivery Lead. Leads the project managers who run JPMC's projects and programs."},
    {'label': 'Account architecture', 'person': 'stephen-mccabe',
     'remit': "Responsible for the overall account architecture across all technology towers. Works closely with account leadership and with each technology area's Sales Engineers and Architects, and sets the focus on the current and future direction for the CX teams."},
    {'label': 'Solutions engineering', 'person': 'michael-spivey',
     'remit': "Leads Solutions Engineering for JPMC, alongside Praveen Chintala."},
]}

# ------------------------------------------------------------------ escalation (order and levels follow the Oct 22 2026 guide)
def step(pid, level, title, phone):
    return {'person': pid, 'level': level, 'title': title, 'phone': phone}

escalation = {
    'nav': 'Escalation Path', 'kicker': 'When you need help fast', 'title': 'Service Escalation Path',
    'tac': {'title': 'Cisco HTTS', 'heading': 'Open a case with HTTS', 'lines': [
        {'label': 'US', 'text': '800-495-9121', 'href': 'tel:+18004959121', 'short': '800-495-9121 (US)'},
        {'label': 'EMEA', 'text': '+44 208 824 8866', 'href': 'tel:+442088248866', 'short': '+44 208 824 8866 (EMEA)'},
        {'label': 'India', 'text': '000 800 100 1040', 'href': 'tel:0008001001040', 'short': '000 800 100 1040 (India)'},
        {'label': 'Singapore', 'text': '800-1204394', 'href': 'tel:8001204394', 'short': '800-1204394 (Singapore)'},
        {'label': 'Australia', 'text': '1800 817 610', 'href': 'tel:1800817610', 'short': '1800 817 610 (Australia)'},
        {'label': 'Japan', 'text': '00531 121879', 'href': 'tel:00531121879', 'short': '00531 121879 (Japan)'},
        {'label': 'Support Case Manager', 'text': 'mycase.cloudapps.cisco.com', 'href': 'https://mycase.cloudapps.cisco.com/case', 'short': 'Open Severity 3 or 4 online'},
    ], 'sub': "Severity 1 and 2: call HTTS. Severity 3 and 4: open the case online. After hours, on weekends and on public holidays, the After Hours Incident Management team engages automatically on Severity 1 and 2 cases."},
    'duty': {'level': 2, 'title': 'HTTS Duty Manager', 'text': 'Call the HTTS numbers above and ask for the on-call Duty Manager.'},
    'steps': [
        step('sam-okonski', 3, 'Ops Lead (HTOM) · US, Eastern', '+1 281 782 7100'),
        step('swetha-koganti', 3, 'Ops Lead (HTOM) · US, Eastern', '+1 469 255 0072'),
        step('ankita-kanyal', 3, 'Ops Lead (HTOM) · US, Central', '+1 972 204 8402'),
        step('taylor-furr', 3, 'Ops Lead (HTOM) · US, Eastern', '+1 919 574 0332'),
        step('naveed-niyamathulla', 3, 'Ops Lead (HTOM) · APAC, India', '+91 98411 19730'),
        step('abhishek-dey', 3, 'Ops Lead (HTOM) · APAC, India', '+91 99589 88556'),
        step('naveen-venkateshaiah', 3, 'Tech Lead (HTE) · US, Eastern', '+1 919 434 3420'),
        step('zack-woolard', 3, 'Tech Lead (HTE) · US, Eastern', '+1 984 216 5974'),
        step('biswadeep-saha', 3, 'Tech Lead (HTE) · APAC, India', '+91 99100 13898'),
        step('syed-ali', 4, 'Delivery Management · US Operations', '+1 732 763 4217'),
        step('ven-krishnamoorthy', 4, 'Delivery Management · APAC Operations', '+65 9731 8154'),
        step('bill-davis', 4, 'Delivery Management · SNS and ANS (DMZ and BP)', '+1 919 886 3936'),
        step('brittney-vincent', 4, 'Delivery Management · ENS and Wireless', '+1 919 392 4189'),
        step('kari-morrison', 4, 'Delivery Management · Collaboration and Security', '+1 512 809 6731'),
        step('ellen-mincey', 4, 'Project Management · SNS', '+1 828 238 5728'),
        step('tanisha-dozier', 4, 'Project Management · ENS and Wireless', '+1 919 392 0044'),
        step('veronica-griffin', 4, 'Project Management · ANS (BP and DMZ) and Security', '+1 919 348 8570'),
        step('emily-reeves', 5, 'Program Management Lead', '+1 919 880 7285'),
        step('robin-owens', 6, 'Services Lead', '+1 614 496 4966'),
        step('moshe-roznitsky', 7, 'CX Director', '+1 201 693 8119'),
        step('sierra-tokanel', 8, 'Client Director', '+1 770 375 7793'),
    ],
    'sub': "Open a case with HTTS first. Most cases never need more than that. If one does, go up the levels in order, as in the Operations Escalation Guide.",
    'notes': [
        {'title': 'What happens automatically', 'text': "After hours, on weekends and on public holidays, the After Hours Incident Management team engages automatically on Severity 1 and 2 cases, so you don't need to escalate just to raise awareness."},
        {'title': 'When to escalate', 'text': "When you believe a case or request isn't getting what you need, when you need it: no clear next step, stalled progress, or a response that doesn't match the business impact. First, tell the case owner what's missing. Still stuck? Contact the next level with the case number, the impact, and what you need by when."},
        {'title': 'Team mailboxes', 'text': "Operations: jpmc-global-ops@cisco.com. Wireless: jpmc-as-wireless@cisco.com."},
    ],
}

# ------------------------------------------------------------------ help
help_ = {
    'kicker': 'Start here', 'title': 'Get help',
    'sub': 'Something broken, a question for an expert, or a question about your account team: start here.',
    'tacTitle': 'Something down? Open a TAC case with HTTS',
    'tacSub': 'HTTS is available 24x7. For Severity 1 or 2 issues, call rather than opening the case online.',
    'tacActions': [
        {'label': 'Severity 1 or 2? Call HTTS 24x7 · US', 'text': '800-495-9121', 'href': 'tel:+18004959121', 'icon': 'phone', 'primary': True, 'region': 'US toll-free'},
        {'label': 'EMEA', 'text': '+44 208 824 8866', 'href': 'tel:+442088248866', 'icon': 'phone', 'region': 'EMEA'},
        {'label': 'India', 'text': '000 800 100 1040', 'href': 'tel:0008001001040', 'icon': 'phone', 'region': 'India'},
        {'label': 'Singapore', 'text': '800-1204394', 'href': 'tel:8001204394', 'icon': 'phone', 'region': 'Singapore'},
        {'label': 'Australia', 'text': '1800 817 610', 'href': 'tel:1800817610', 'icon': 'phone', 'region': 'Australia'},
        {'label': 'Japan', 'text': '00531 121879', 'href': 'tel:00531121879', 'icon': 'phone', 'region': 'Japan'},
        {'label': 'Severity 3 or 4: open a case online', 'text': 'Support Case Manager', 'href': 'https://mycase.cloudapps.cisco.com/case', 'icon': 'external'},
        {'label': 'Local numbers by country', 'text': 'Worldwide numbers', 'href': 'https://www.cisco.com/c/en/us/support/web/tsd-cisco-worldwide-contacts.html', 'icon': 'globe'},
        {'label': 'Chat, case and RMA status', 'text': 'AI Assistant for Support', 'href': 'https://supportassistant.cisco.com/', 'icon': 'message'},
        {'label': 'All cases and RMAs', 'text': 'Cisco IQ', 'href': 'https://iq.cisco.com/', 'icon': 'grid'},
    ],
    'tacTip': "Have your Cisco.com ID and the device serial number or contract number ready, and describe the business impact so the case gets the right severity. For Severity 1 and 2, ask for the on-call Duty Manager if you need more attention.",
    'severity': [
        {'level': 'Severity 1', 'what': 'Network down or critical impact to business operations'},
        {'level': 'Severity 2', 'what': 'Operations severely degraded or significantly impacted'},
        {'level': 'Severity 3', 'what': 'Performance impaired, but most operations still work'},
        {'level': 'Severity 4', 'what': 'Question about product capabilities, setup, or configuration'},
    ],
    'severityNote': "These are Cisco's standard severity definitions. Your support agreement sets the response terms.",
    'rma': {
        'title': 'Replace failed hardware (RMA)', 'sub': 'Hardware replacement is part of Cisco Support. It always starts with a case.',
        'steps': [
            {'title': 'Open a case', 'text': "By phone for urgent issues, or in Support Case Manager with the device's serial number. In Support Case Manager you can choose Request RMA."},
            {'title': 'Cisco confirms the failure', 'text': 'The support engineer diagnoses the problem, creates the RMA, and arranges for the replacement part to ship to you.'},
            {'title': 'Track the replacement', 'text': 'Use the RMA number in the Returns Portal, or ask the AI Assistant for Support.'},
            {'title': 'Return the failed part', 'text': "Within 10 calendar days of receiving the replacement. Remove any sensitive data first and use Cisco's return label."},
        ],
        'links': [
            {'title': 'Track RMA status', 'text': 'Returns Portal, by RMA number', 'url': 'https://www.cisco.com/c/en/us/support/returns/rma.html?wf=TrackRMA'},
            {'title': 'Track the replacement part', 'text': 'Shipping status of the new part', 'url': 'https://www.cisco.com/c/en/us/support/returns/rma.html?wf=TrackReplacement'},
            {'title': 'Print a return label', 'text': 'For sending the failed part back', 'url': 'https://www.cisco.com/c/en/us/support/returns/rma.html?wf=PrintLabel'},
            {'title': 'Arrange a pickup', 'text': 'Schedule collection of the failed part', 'url': 'https://www.cisco.com/c/en/us/support/returns/rma.html?wf=ArrangeShipping'},
            {'title': 'Packing and shipping', 'text': 'How to pack a return', 'url': 'https://www.cisco.com/c/en/us/support/returns/pack-shipment.html'},
            {'title': 'RMA policy and FAQ', 'text': 'Return rules and common questions', 'url': 'https://www.cisco.com/c/en/us/support/returns/faq.html'},
        ],
        'note': "How fast a replacement arrives depends on the device's RMA service level. JPMC can request a service-level uplift: ask your Operations team (jpmc-global-ops@cisco.com). Send back only the replaced part, with the serial number that matches the RMA.",
    },
    'advisories': {
        'title': 'Security advisory out?',
        'sub': "Cisco's Product Security Incident Response Team (PSIRT) publishes an advisory when a Cisco product has a vulnerability, usually once a fix is ready. Advisory ratings (Critical, High, Medium) aren't case severities.",
        'schedule': 'Most advisories come out on the first and third Wednesday of each month (UTC), with a notice a week before. Urgent ones, such as actively exploited vulnerabilities, can come any day.',
        'publishUTC': 16,
        'steps': [
            {'title': 'Check what is affected', 'text': 'Cisco IQ, included with Cisco Support, shows each advisory and marks the devices it affects.', 'link': {'text': 'Cisco IQ', 'url': 'https://iq.cisco.com/'}},
            {'title': 'Confirm the release', 'text': "The Software Checker covers ASA, Secure Firewall, IOS, IOS XE and NX-OS, including ACI-mode switches, but it doesn't know which features you've turned on. For APIC, ISE and the SD-WAN controllers, use the fixed releases in the advisory.", 'link': {'text': 'Cisco Software Checker', 'url': 'https://sec.cloudapps.cisco.com/security/center/softwarechecker.x'}},
            {'title': 'Plan the upgrade', 'text': "Move to the fixed release. Your Service Delivery Manager and your technology's engineers help you plan the change.", 'link': {'text': "Find your technology's team", 'url': '#finder'}},
        ],
        'links': [
            {'title': 'Cisco Security Advisories', 'text': 'Every advisory, filtered by product', 'url': 'https://sec.cloudapps.cisco.com/security/center/publicationListing.x'},
            {'title': 'Publication schedule', 'text': 'When and how Cisco publishes advisories', 'url': 'https://sec.cloudapps.cisco.com/security/center/resources/risk-based-disclosure'},
            {'title': 'Security Advisories RSS feed', 'text': 'Includes the advance notices', 'url': 'https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml'},
            {'title': 'Recommended ACI releases', 'text': "Cisco's recommended APIC and switch releases", 'url': 'https://www.cisco.com/c/en/us/td/docs/switches/datacenter/aci/apic/sw/recommended-release/b_Recommended_Cisco_ACI_Releases.html'},
            {'title': 'My Notifications', 'text': 'Email alerts for advisories, Field Notices and end of life', 'url': 'https://www.cisco.com/c/en/us/support/web/tools/cns/notifications.html'},
        ],
        'note': "Think a vulnerability is being exploited in your network, or it's causing an outage? Open a case, say it's a security incident, and ask for PSIRT to be brought in. Call for Severity 1 or 2. Older devices stop getting security fixes at their End of Vulnerability/Security Support date, before their last day of support.",
        'printNote': 'Cisco IQ shows which devices an advisory affects. Exploited? Open a case and call for Severity 1 or 2.',
    },
}

# ------------------------------------------------------------------ topics ("I need help with...")
topics = [
    {'id': 'ops', 'title': 'Cases and operations', 'blurb': 'Case follow-up, incidents, RMAs', 'icon': 'headset',
     'people': ['syed-ali', 'sam-okonski', 'swetha-koganti', 'ankita-kanyal', 'taylor-furr'],
     'note': 'To open a case, call HTTS for Severity 1 and 2, or use Support Case Manager. Operations team mailbox: jpmc-global-ops@cisco.com.'},
    {'id': 'apac', 'title': 'APAC coverage', 'blurb': 'Operations outside US hours', 'icon': 'globe',
     'people': ['ven-krishnamoorthy', 'naveed-niyamathulla', 'abhishek-dey', 'krithika-nakshatri', 'biswadeep-saha', 'lawrance-prabhu']},
    {'id': 'dc', 'title': 'Data center and ACI', 'blurb': 'ACI, Nexus, compute', 'icon': 'server',
     'people': ['bill-davis', 'adam-ledford', 'deepika-manem', 'silpa-cherravuru', 'aru-muthaiah', 'akvilina-akstinaite', 'zack-woolard', 'naveen-venkateshaiah']},
    {'id': 'corewan', 'title': 'Core and WAN', 'blurb': 'Backbone, routing, WAN', 'icon': 'route',
     'people': ['bill-davis', 'ben-parrish', 'davide-dambra', 'bo-huang', 'omar-garcia-ramirez', 'pong-tin']},
    {'id': 'sdwan', 'title': 'SD-WAN', 'blurb': 'Contacts coming soon', 'icon': 'globe', 'placeholder': True,
     'people': ['stephen-mccabe'],
     'placeholderNote': 'Placeholder: the SD-WAN contacts for JPMC are still to be added. Until then, Stephen McCabe (account architecture across all technology towers) can point you to the right person. For an issue, open a case with HTTS.'},
    {'id': 'campus', 'title': 'Campus and retail', 'blurb': 'Corporate campus and retail branch networks', 'icon': 'network',
     'people': ['brittney-vincent', 'ben-parrish', 'luis-avalos', 'raul-maltos', 'bo-huang', 'tanisha-dozier']},
    {'id': 'wireless', 'title': 'Wireless', 'blurb': 'Wi-Fi design and operations', 'icon': 'wifi',
     'people': ['brittney-vincent', 'tanner-richey', 'georges-lauture', 'rick-maus', 'sairam-jonagadla-rajendra', 'tanisha-dozier'],
     'note': 'Wireless team mailbox: jpmc-as-wireless@cisco.com.'},
    {'id': 'security', 'title': 'Security', 'blurb': 'ISE, VPN, firewall, email security', 'icon': 'shield',
     'people': ['kari-morrison', 'brittney-vincent', 'mani-srinivasan', 'saravanan-manoharan', 'alberto-arriaga', 'joel-garcia', 'miguel-villarreal-de-la-cruz', 'jason-dixon', 'rick-smithart', 'juan-velasquez', 'veronica-griffin']},
    {'id': 'bpdmz', 'title': 'Business partner and DMZ', 'blurb': 'Partner connectivity and DMZ networks', 'icon': 'key',
     'people': ['bill-davis', 'adam-ledford', 'raul-maltos', 'pong-tin', 'veronica-griffin']},
    {'id': 'collab', 'title': 'Voice and video', 'blurb': 'Collaboration technologies', 'icon': 'chat',
     'people': ['kari-morrison', 'andrew-lythgoe', 'jay-delamar', 'tim-kubiak', 'jyoti-dugar', 'chris-sauby']},
    {'id': 'architecture', 'title': 'Architecture and design', 'blurb': 'Design, standards, change planning', 'icon': 'layers',
     'people': ['stephen-mccabe', 'ben-parrish', 'adam-ledford', 'mani-srinivasan', 'andrew-lythgoe']},
    {'id': 'automation', 'title': 'Automation', 'blurb': 'Scripting, APIs, automated changes', 'icon': 'cpu',
     'people': ['jorge-gomez-velasquez', 'akvilina-akstinaite', 'aleksandra-wicek-zurek', 'tomas-kozon', 'piotr-lison']},
    {'id': 'assets', 'title': 'Returns and assets', 'blurb': 'RMA uplifts, installed base, coverage', 'icon': 'package',
     'people': ['rob-rengel', 'veronica-griffin', 'syed-ali'],
     'note': 'For failed hardware, open a case first. Rob Rengel and Veronica Griffin help with assets and RMA uplifts.',
     'noteLink': {'text': 'How to replace failed hardware', 'href': '#rma'},
     'printNote': 'For failed hardware, open a case first.'},
    {'id': 'projects', 'title': 'Projects and programs', 'blurb': 'Project status, planning, change', 'icon': 'calendar',
     'people': ['emily-reeves', 'ellen-mincey', 'tanisha-dozier', 'veronica-griffin', 'kevin-klenk', 'doug-mohr', 'isaac-bullman', 'phil-connell', 'josh-morrisette', 'bradley-rose']},
    {'id': 'account', 'title': 'Account and purchasing', 'blurb': 'Your account team, services and contracts', 'icon': 'award',
     'people': ['sierra-tokanel', 'frank-kauffman', 'toby-livingston', 'dan-olson'], 'buy': ['frank-kauffman']},
    {'id': 'se', 'title': 'Solutions engineering', 'blurb': 'Technical guidance ahead of a change', 'icon': 'users',
     'people': ['michael-spivey', 'praveen-chintala', 'jurgen-baucke', 'leo-lorenzo', 'stephen-mccabe', 'karl-metzelaar']},
]

# ------------------------------------------------------------------ how we work
promise = {
    'title': 'How we work with JPMC', 'sub': 'Five commitments you can hold us to.',
    'commitments': [
        {'title': 'Reach the right people fast', 'text': 'Call HTTS for Severity 1 and 2, or open a case online for Severity 3 and 4. A Duty Manager is one call away.',
         'proof': 'Get help and the escalation path', 'link': '#sos'},
        {'title': 'Always covered', 'text': 'After hours, on weekends and on public holidays, the After Hours Incident Management team engages automatically on Severity 1 and 2 cases.',
         'proof': 'Escalation path', 'link': '#escalation'},
        {'title': 'A named person for every technology', 'text': 'Each technology has a Service Delivery Manager and an engineering team you can contact directly.',
         'proof': 'Who to contact', 'link': '#finder'},
        {'title': 'One path up', 'text': 'If a case is not getting what you need, there is a clear ladder from HTTS to the Client Director, with phone and email at every level.',
         'proof': 'Escalation path', 'link': '#escalation'},
        {'title': 'Regular reviews', 'text': 'We review operations with you every month: the second Tuesday of each month, 10:30 to 11:30.',
         'proof': 'Monthly Operations Review', 'link': '#owners'},
    ],
    'hold': {'lead': 'Falling short on any of these? Tell', 'people': ['moshe-roznitsky', 'sierra-tokanel']},
}

# ------------------------------------------------------------------ resources
resources = {
    'kicker': 'Tools and terms', 'title': 'Resources',
    'links': [
        {'group': 'Support tools', 'title': 'Support Case Manager', 'text': 'Open and track cases', 'url': 'https://mycase.cloudapps.cisco.com/case'},
        {'group': 'Support tools', 'title': 'AI Assistant for Support', 'text': 'Chat, case and RMA status', 'url': 'https://supportassistant.cisco.com/'},
        {'group': 'Support tools', 'title': 'Cisco IQ', 'text': 'Devices, cases, advisories and end of life', 'url': 'https://iq.cisco.com/'},
        {'group': 'Support tools', 'title': 'Worldwide support numbers', 'text': 'Support contacts by country', 'url': 'https://www.cisco.com/c/en/us/support/web/tsd-cisco-worldwide-contacts.html'},
        {'group': 'Support tools', 'title': 'Bug Search Tool', 'text': 'Look up known bugs and fixed releases', 'url': 'https://bst.cloudapps.cisco.com/bugsearch/'},
        {'group': 'Coverage and service', 'title': 'Serial number checker', 'text': 'Check whether a serial number is on a contract', 'url': 'https://cway.cisco.com/sncheck/'},
        {'group': 'Coverage and service', 'title': 'Cisco Commerce Workspace Renewals (CCW-R)', 'text': 'Contract and serial number lookup', 'url': 'https://ccrc.cisco.com/ccwr/'},
        {'group': 'Coverage and service', 'title': 'Service Availability Matrix', 'text': 'Which services are available where', 'url': 'https://sam.cisco.com/sam/ext/search'},
        {'group': 'Coverage and service', 'title': 'Warranty exclusions', 'text': "What Cisco's warranty doesn't cover", 'url': 'https://www.cisco.com/c/en/us/products/warranties/warranty-doc-c99-740959.html'},
        {'group': 'Stay informed', 'title': 'Security advisories', 'text': 'Cisco PSIRT publications', 'url': 'https://sec.cloudapps.cisco.com/security/center/publicationListing.x'},
        {'group': 'Stay informed', 'title': 'Cisco Software Checker', 'text': 'Check releases against security advisories', 'url': 'https://sec.cloudapps.cisco.com/security/center/softwarechecker.x'},
        {'group': 'Stay informed', 'title': 'Field Notices', 'text': 'Product issues that need action', 'url': 'https://www.cisco.com/c/en/us/support/field-notices/index.html'},
        {'group': 'Stay informed', 'title': 'My Notifications', 'text': 'Email alerts for security advisories, Field Notices, and end of life', 'url': 'https://www.cisco.com/c/en/us/support/web/tools/cns/notifications.html'},
        {'group': 'Learning', 'title': 'Cisco U.', 'text': 'Training, learning paths, and certifications', 'url': 'https://u.cisco.com/'},
    ],
    'glossaryTitle': 'Glossary',
    'glossary': [
        {'term': 'TAC', 'def': "Cisco's Technical Assistance Center. For JPMC, cases are opened with HTTS, the High Touch Technical Services team."},
        {'term': 'HTTS', 'def': 'High Touch Technical Services. The Cisco support team that works JPMC cases and incidents, with coverage in the US and APAC.'},
        {'term': 'HTOM', 'def': 'High Touch Operations Manager. An operations lead on the HTTS team, listed at Level 3 of the escalation path.'},
        {'term': 'HTE', 'def': 'High Touch Engineer. A technical lead on the HTTS team, listed at Level 3 of the escalation path.'},
        {'term': 'Duty Manager', 'def': 'The on-call HTTS manager. Call the HTTS numbers and ask for the on-call Duty Manager.'},
        {'term': 'SDM', 'def': 'Service Delivery Manager. Your day-to-day contact for service delivery in a technology area.'},
        {'term': 'CX', 'def': 'Customer Experience. The Cisco organization that delivers services and support to JPMC.'},
        {'term': 'SNS', 'def': 'The Cisco delivery group for data center and core WAN.'},
        {'term': 'ENS', 'def': 'The Cisco delivery group for campus, retail and wireless.'},
        {'term': 'ANS', 'def': 'The Cisco delivery group for security, business partner and DMZ networks.'},
        {'term': 'RMA', 'def': 'Return Material Authorization. The process for replacing failed hardware.'},
        {'term': 'RMA uplift', 'def': 'A request for a faster RMA service level than the device normally has.'},
        {'term': 'Cisco IQ', 'def': 'A Cisco Support tool that shows your devices and cases, and which devices a security advisory, Field Notice or end-of-life notice affects.'},
        {'term': 'PSIRT', 'def': "Cisco's Product Security Incident Response Team. It publishes security advisories."},
        {'term': 'Field Notice', 'def': 'A Cisco notice about a product issue that needs action.'},
        {'term': 'Cisco.com ID (CCO ID)', 'def': 'Your Cisco.com account. You need it to open cases, request RMAs and download software.'},
        {'term': 'ACI', 'def': 'Cisco Application Centric Infrastructure, managed with the APIC controller.'},
        {'term': 'ISE', 'def': 'Cisco Identity Services Engine, for identity and network access.'},
        {'term': 'SD-WAN', 'def': "Cisco's software-defined WAN."},
    ],
}

meta = {
    'title': 'Cisco for JPMC', 'subtitle': 'Your Cisco account guide', 'customer': 'JPMC', 'updated': 'December 2026',
    'intro': "Everything JPMC needs from Cisco in one place: who to call, who is on your Cisco team, and how escalation works. Search for anyone, or start with what you need.",
    'tagline': 'Your team, your escalation path, and how to get help.',
    'feedback': {'text': 'Spot something out of date?', 'person': 'robin-owens', 'label': 'Tell Robin Owens'},
    'buildYear': 2026,
    'glance': [
        {'k': '24x7 HTTS', 'v': 'Severity 1 and 2: call · Severity 3 and 4: open a case online', 'href': '#sos'},
        {'k': 'Operations coverage', 'v': 'Duty managers and engineers in the US, India and Singapore', 'href': '#team'},
        {'k': 'Monthly Operations Review', 'v': 'Second Tuesday of each month', 'href': '#how-we-work'},
    ],
    'meetings': [{'name': 'Monthly Operations Review with JPMC', 'when': 'Second Tuesday of each month, 10:30 to 11:30'}],
}

architecture = {
    'id': 'architecture', 'title': 'Account architecture',
    'sub': 'How the account architect connects to the account team: a direct line to Solutions Engineering and a dotted line to account leadership.',
    'person': 'stephen-mccabe', 'direct': 'michael-spivey', 'dotted': 'sierra-tokanel',
    'directLabel': 'Direct line', 'dottedLabel': 'Dotted line',
    'respTitle': 'Responsibilities',
    'responsibilities': [
        'Responsible for the overall account architecture across all technology towers',
        'Works closely with account leadership',
        "Aligns with each technology area's focused Sales Engineers and Architects",
        'Sets a tight focus on the current and future direction for the CX teams',
    ],
}

DATA = {'meta': meta, 'architecture': architecture, 'sections': sections, 'escalation': escalation, 'promise': promise, 'roles': roles,
        'people': people, 'portfolio': {'help': help_, 'topics': topics, 'resources': resources}, 'assets': {'logos': {}}}

# ---- integrity checks
ids = set(people)
def refs():
    for s in sections:
        for c in (s.get('columns') or [s]):
            for g in c['groups']:
                yield from g['people']
    for st in escalation['steps']:
        yield st['person']
    for r in roles['items']:
        yield r['person']
    for t in topics:
        yield from t['people']
        yield from t.get('buy', [])
    yield from promise['hold']['people']
    yield meta['feedback']['person']
missing = sorted({r for r in refs() if r not in ids})
assert not missing, missing

if __name__ == '__main__':
    print(len(people), 'people;', len(topics), 'topics;', len(escalation['steps']), 'escalation steps')
    unused = sorted(ids - set(refs()))
    print('people not placed anywhere:', unused)
