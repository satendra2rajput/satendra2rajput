#!/usr/bin/env python3
"""
Regenerates every animated SVG in ../assets  (python3 scripts/build.py).
Edit the text / numbers below, run it, commit the new SVGs. Needs: Pillow (only for measuring text widths).
"""
import base64
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from svgkit import Scene, measure, esc, FONT_STACK, MONO_STACK  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'assets')
os.makedirs(OUT, exist_ok=True)

with open(os.path.join(HERE, 'portrait.webp'), 'rb') as f:
    PORTRAIT = base64.b64encode(f.read()).decode()


def write(name, scene):
    svg = scene.render()
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(svg)
    print(f'{name:22s} {len(svg) / 1024:6.1f} KB')


def chip(s, x, y, label, dep=None, fill='soft', color='ink', size=12.5, weight=600, h=30, stroke=None, padx=14, bg=None):
    """pill with typed label; returns width"""
    tw = measure(label, size, weight)
    w = tw + padx * 2
    b = s.box(x, y, w, h, r=h / 2, fill=fill, stroke=stroke, dep=dep)
    s.text(x + padx, y + h / 2 + size * 0.35, label, size, weight, color, bg or fill, dep=b)
    return w


# ============================================================================== section headers
SECTIONS = [
    ('sec-01', '01', 'About', 'Professional summary'),
    ('sec-02', '02', 'Tech Stack', 'Core skills and tools'),
    ('sec-03', '03', 'Experience', 'Career timeline'),
    ('sec-04', '04', 'Impact', 'Measured outcomes'),
    ('sec-05', '05', 'Projects', 'Selected work'),
    ('sec-06', '06', 'Open Source', '@serotask packages on npm'),
    ('sec-07', '07', 'Education', 'Academic background'),
    ('sec-08', '08', 'Activity', 'GitHub contributions'),
    ('sec-09', '09', 'Contact', 'Get in touch'),
]


def section(num, title, tag):
    s = Scene(f'sec-{num}', 900, 64, cursors=2, target=1.7, hold=12, panel=True, panel_r=22, label=title)
    c = s.box(20, 14, 36, 36, r=18, fill='ink')
    s.text(38, 37.2, num, 13, 700, 'bg', 'ink', dep=c, anchor='middle')
    t = s.text(72, 41.5, title, 27, 800, 'ink', 'bg')
    s.text(72 + t.w + 16, 40, tag, 14, 500, 'muted', 'bg')
    return s


# ============================================================================== hero
def hero():
    s = Scene('hero', 900, 450, cursors=3, target=4.6, hold=11,
              label='Satendra Rajput: Senior Software Engineer, Angular and Java Spring Boot')
    # tag pill
    label = 'Senior Software Engineer · Angular + Java'
    tw = measure(label, 13, 600)
    tag = s.box(40, 40, tw + 62, 36, r=18, fill='card', stroke='line')
    s.pop('<circle cx="58" cy="58" r="5" fill="var(--green)"/><circle cx="58" cy="58" r="9" fill="var(--green)" opacity=".18"/>', 49, 49, 18, 18, dep=tag)
    s.text(76, 62.6, label, 13, 600, 'ink', 'card', dep=tag)

    # headline
    s.text(38, 150, 'I build', 66, 800, 'ink', 'bg')
    phrases = ['fintech UIs', 'REST APIs', 'dashboards', 'workflows']
    slot_y = 226
    s.text(38, slot_y, phrases[0], 66, 800, 'accent', 'bg')
    s.text(40, 274, 'with Angular, Java & Spring Boot.', 26, 600, 'muted', 'bg')

    def slot(sc):
        css, svg = [], []
        t0 = sc.build_end + 2.2
        step = 2.0
        tD = t0 + step * 3
        for i, ph in enumerate(phrases[1:], start=1):
            on = t0 + step * (i - 1)
            k = f'slot{i}'
            a, b, c, d = sc.pct(on), sc.pct(on + 0.25), sc.pct(tD), sc.pct(tD + 0.25)
            css.append(f'@keyframes {k}{{0%,{a}{{opacity:0}}{b},{c}{{opacity:1}}{d},100%{{opacity:0}}}}.{k}{{opacity:0;animation:{k} {sc.loop}s linear infinite}}')
            svg.append(
                f'<g class="{k}"><rect x="30" y="{slot_y - 66}" width="450" height="84" fill="var(--bg)"/>'
                f'<text x="38" y="{slot_y}" font-family="{FONT_STACK}" font-size="66" font-weight="800" fill="var(--accent)" '
                f'textLength="{measure(ph, 66, 800):.1f}" lengthAdjust="spacingAndGlyphs">{esc(ph)}</text></g>'
            )
        return ''.join(css), ''.join(svg)

    s.custom.append(slot)

    items, ny = s.rich(40, 316, [('Software engineer with ', 400, 'muted'), ('4.5+ years', 700, 'ink'),
                                  (' building banking & fintech applications with Angular and Java. Creator of ', 400, 'muted'),
                                  ('Serotask', 700, 'ink'), ('.', 400, 'muted')], size=15.5, maxw=430, line_h=24, bg='bg')

    # facts
    fx = 40
    for i, (big, small) in enumerate([('4.5+', 'Years experience'), ('Fintech', 'Banking & payments'), ('Serotask', 'Creator')]):
        if i:
            s.box(fx - 18, 384, 1.6, 44, r=0, fill='line')
        b = s.text(fx, 408, big, 24, 800, 'ink', 'bg')
        sm = s.text(fx, 428, small, 12.5, 500, 'muted', 'bg')
        fx += max(b.w, sm.w) + 40

    # portrait card
    s.defs.append('<clipPath id="pc"><rect x="500" y="36" width="364" height="384" rx="30"/></clipPath>')
    card = s.box(500, 36, 364, 384, r=30, fill='blue')
    rings = ''.join(f'<circle cx="690" cy="330" r="{r}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1.5"/>' for r in (150, 112, 74))
    s.shape(f'<g clip-path="url(#pc)">{rings}</g>', 540, 180, 300, 240, dep=card)
    s.media(f'<image href="data:image/webp;base64,{PORTRAIT}" x="500" y="50" width="364" height="370" preserveAspectRatio="xMidYMax slice" clip-path="url(#pc)"/>',
            500, 50, 364, 370, bg='blue', dep=card, axis='y', cover_clip='url(#pc)')

    def badge(x, y, letter, lc, label, w):
        return (f'<g><rect x="{x}" y="{y}" width="{w}" height="42" rx="21" fill="var(--card)" stroke="var(--line)"/>'
                f'<circle cx="{x + 21}" cy="{y + 21}" r="13" fill="{lc}"/>'
                f'<text x="{x + 21}" y="{y + 25.2}" text-anchor="middle" font-family="{FONT_STACK}" font-size="12" font-weight="800" fill="#fff">{letter}</text>'
                f'<text x="{x + 42}" y="{y + 25.5}" font-family="{FONT_STACK}" font-size="13" font-weight="700" fill="var(--ink)">{esc(label)}</text></g>')

    bw1 = measure('Angular', 13, 700) + 58
    bw2 = measure('Spring Boot', 13, 700) + 58
    bw3 = measure('years experience', 13, 700) + 68
    s.pop(badge(470, 150, 'A', '#dd0031', 'Angular', bw1), 470, 150, bw1, 42, dep=card)
    s.pop(badge(704, 62, 'S', '#4f9a2a', 'Spring Boot', bw2), 704, 62, bw2, 42, dep=card)
    bw3 = measure('Java', 13, 700) + 58
    s.pop(badge(462, 350, 'J', '#e76f00', 'Java', bw3), 462, 350, bw3, 42, dep=card)

    return s


# ============================================================================== about
def about():
    s = Scene('about-card', 900, 330, cursors=4, target=4.0, hold=12, label='About Satendra: Senior Software Engineer, 4.5+ years in banking and fintech')
    left = s.box(24, 24, 560, 282, r=28, fill='card', stroke='line', shadow=True)
    s.text(52, 78, "Hi, I'm Satendra", 34, 800, 'ink', 'card', dep=left)
    s.text(52, 104, 'Senior Software Engineer · Angular + Java Spring Boot', 14, 700, 'accent', 'card', dep=left)
    body = ("I build Axis Bank's Loan Origination System, a business-critical platform for end-to-end loan journeys: "
            "scalable full-stack features, configuration-driven workflows and dealer dashboards. Earlier I shipped "
            "fintech modules for AEPS, Micro-ATM, recharge and bill payments with JWT-based RBAC.")
    items, y = s.rich(52, 134, [(body, 400, 'muted')], size=14.5, maxw=500, line_h=23, bg='card', dep=left)
    cx = 52
    cy = 252
    for lab in ['Axis Bank LOS', 'ADCB LOS', 'AEPS', 'Micro-ATM', 'Serotask']:
        w = chip(s, cx, cy, lab, dep=left, size=12, h=30)
        cx += w + 8

    right = s.box(604, 24, 272, 282, r=28, fill='blue')
    s.text(632, 124, '4.5+', 78, 800, 'white', '#2b59ff', dep=right)
    s.text(632, 158, 'years building banking', 16, 600, '#dfe6ff', '#2b59ff', dep=right)
    s.text(632, 180, '& fintech applications', 16, 600, '#dfe6ff', '#2b59ff', dep=right)
    cx, cy = 632, 206
    for lab in ['Angular', 'Spring Boot']:
        tw = measure(lab, 12, 700) + 24
        b = s.box(cx, cy, tw, 28, r=14, fill='#ffffff', dep=right)
        s.text(cx + 12, cy + 18.2, lab, 12, 700, '#0e0e10', '#ffffff', dep=b)
        cx += tw + 8
    cx, cy = 632, 242
    for lab in ['TypeScript', 'RxJS', 'MySQL']:
        tw = measure(lab, 12, 700) + 24
        b = s.box(cx, cy, tw, 28, r=14, fill='#ffffff', opacity=0.18, dep=right)
        s.text(cx + 12, cy + 18.2, lab, 12, 700, '#ffffff', '#2b59ff', dep=b)
        cx += tw + 8
    return s


# ============================================================================== skills marquee
ROW1 = ['Angular', 'TypeScript', 'JavaScript', 'RxJS', 'SCSS', 'HTML', 'Java', 'Spring Boot', 'REST API']
ROW2 = ['Spring Security', 'JWT', 'System Design', 'DSA', 'MySQL', 'JPA', 'Hibernate', 'Git', 'Docker', 'Linux', 'Nginx', 'Jenkins']


GROUPS = [('Frontend', ['Angular', 'TypeScript', 'JavaScript', 'RxJS', 'SCSS', 'HTML']),
          ('Backend', ['Java', 'Spring Boot', 'REST API', 'Spring Security', 'JWT', 'System Design', 'DSA']),
          ('Database', ['MySQL', 'JPA', 'Hibernate']),
          ('Tools', ['Git', 'GitHub', 'Docker', 'Linux', 'Nginx', 'Jenkins']),
          ('Currently learning', ['Spring AI', 'LLM', 'GenAI', 'LangChain', 'RAG', 'Vector DB', 'OpenAI', 'Gemini'])]


def flow(labels, maxw, size=12.5, h=30, gap=8, padx=14):
    rows, x, y = [], 0.0, 0.0
    for lab in labels:
        w = measure(lab, size, 600) + padx * 2
        if x and x + w > maxw:
            x, y = 0.0, y + h + gap
        rows.append((lab, x, y, w))
        x += w + gap
    return rows, y + h


def skills():
    s = Scene('skills', 900, 10, cursors=1, label='Tech stack: Angular, TypeScript, RxJS, Java, Spring Boot, MySQL, Docker and more')
    pad, top = 24, 62
    inner = 414 - 48
    lay = {n: flow(items, inner if n != 'Currently learning' else 852 - 48) for n, items in GROUPS}
    h1 = top + max(lay['Frontend'][1], lay['Backend'][1]) + 24
    h2 = top + max(lay['Database'][1], lay['Tools'][1]) + 24
    h3 = top + lay['Currently learning'][1] + 24
    pos = {'Frontend': (24, 24, 414, h1), 'Backend': (462, 24, 414, h1),
           'Database': (24, 24 + h1 + 16, 414, h2), 'Tools': (462, 24 + h1 + 16, 414, h2),
           'Currently learning': (24, 24 + h1 + h2 + 32, 852, h3)}
    for n, items in GROUPS:
        x, y, w, h = pos[n]
        card = s.box(x, y, w, h, r=22, fill='card', stroke='line', shadow=True)
        s.box(x + 24, y + 24, 4, 18, r=2, fill='accent', dep=card)
        s.text(x + 38, y + 39, n, 15, 700, 'ink', 'card', dep=card)
        rows, _ = lay[n]
        for lab, cx, cy, cw in rows:
            chip(s, x + 24 + cx, y + top + cy - 6, lab, dep=card, size=12.5, h=30)
    s.h = 24 + h1 + h2 + h3 + 32 + 24
    return s


# ============================================================================== experience (LinkedIn-style)
import datetime


def logo_uri(name):
    return 'data:image/png;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'logos', name + '.png'), 'rb').read()).decode()

MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


def _months(a, b):
    return (b[0] - a[0]) * 12 + (b[1] - a[1]) + 1  # LinkedIn counts both end months


def _dur(n):
    y, m = divmod(n, 12)
    return ' '.join(p for p in [f'{y} yr' + ('s' if y > 1 else '') if y else '', f'{m} mo' + ('s' if m > 1 else '') if m else ''] if p)


def _span(a, b):
    now = datetime.date.today()
    e = (now.year, now.month) if b is None else b
    lab = f'{MON[a[1] - 1]} {a[0]} – ' + ('Present' if b is None else f'{MON[b[1] - 1]} {b[0]}')
    return f'{lab} · {_dur(_months(a, e))}', _months(a, e)


EXP = [
    dict(logo='serotask', color='#2b59ff', company='Serotask', title='Creator', type='Self-employed', start=(2026, 7), end=None,
         bullets=['PDF, image and developer tools, plus an online canvas and a QR code generator',
                  '130+ tools in one fast interface, no sign-up needed',
                  'Publishes reusable Angular and JS packages under the @serotask npm scope'],
         skills='Angular · TypeScript · npm packages'),
    dict(logo='vastika', color='#0e0e10', company='Vastika Technologies', type='Full-time',
         roles=[dict(title='Senior Software Engineer', start=(2026, 10), end=None,
                     bullets=['Develop scalable applications using Angular, Java and Spring Boot',
                              'Build dynamic loan workflows and dealer-focused dashboards',
                              'Integrate and optimize REST APIs and backend services']),
                dict(title='Software Engineer', start=(2025, 12), end=(2026, 9),
                     bullets=['Developed LOS modules for loan applications, uploads and eligibility checks',
                              'Built dynamic UI workflows and dealer-focused features',
                              'Integrated REST APIs; resolved bugs and improved UI performance'])],
         skills='Angular · Java · Spring Boot · REST APIs'),
    dict(logo='redmil', color='#dd0031', company='Redmil Business Mall', type='Full-time',
         roles=[dict(title='Software Engineer', start=(2024, 5), end=(2025, 11),
                     bullets=['Full-stack applications with Angular 18 and Java Spring Boot',
                              'Fintech modules: AEPS, Micro-ATM, Recharge and Bill Payments',
                              'JWT-based RBAC and biometric device integration; errors down 40%']),
                dict(title='Angular Developer', start=(2022, 4), end=(2024, 4),
                     bullets=['Expanded and optimized Angular applications for financial services',
                              'Reusable dashboard components cut dev time for new modules by 40%',
                              'Zone-less patterns and manual change detection cut UI latency by 35%'])],
         skills='Angular · Java · Spring Boot · JWT · RBAC'),
]


def experience():
    s = Scene('experience-v2', 900, 960, label='Experience: Serotask, Vastika Technologies, Redmil Business Mall')
    X, W, TX = 24, 852, 118  # card x / width, text x

    def draw(card):
        """lays out the card; with card=None it only measures the height"""
        def T(*a, **k):
            if card is not None:
                s.text(*a, dep=card, **k)
        y = 46
        for n, e in enumerate(EXP):
            if n:
                if card is not None:
                    s.box(X + 28, y - 12, W - 56, 1.2, r=0, fill='line', dep=card)
                y += 12
            top = y
            if card is not None:
                s.pop(f'<g><rect x="{X + 28}.5" y="{top}.5" width="51" height="51" rx="10" fill="#ffffff" stroke="var(--line)"/><image href="{logo_uri(e["logo"])}" x="{X + 32}" y="{top + 4}" width="44" height="44" preserveAspectRatio="xMidYMid meet"/></g>', X + 28, top, 52, 52, dep=card)
            if 'roles' not in e:
                meta, _ = _span(e['start'], e['end'])
                T(TX, top + 18, e['title'], 16.5, 700, 'ink', 'card')
                T(TX, top + 39, f"{e['company']} · {e['type']}", 13.5, 500, 'ink', 'card')
                T(TX, top + 59, meta, 13, 500, 'muted', 'card')
                by = top + 88
                blist = e['bullets']
                for t in blist:
                    T(TX, by, '•', 13.5, 800, 'muted', 'card')
                    T(TX + 14, by, t, 13.5, 500, 'ink', 'card')
                    by += 22
                T(TX, by + 10, 'Skills: ' + e['skills'], 12.5, 600, 'muted', 'card')
                y = by + 34
            else:
                allm = _months(min(r['start'] for r in e['roles']), max((r['end'] or (9999, 12)) if r['end'] else (datetime.date.today().year, datetime.date.today().month) for r in e['roles']))
                T(TX, top + 18, e['company'], 16.5, 700, 'ink', 'card')
                T(TX, top + 39, f"{e['type']} · {_dur(allm)}", 13.5, 500, 'muted', 'card')
                ry = top + 78
                first_dot = ry - 5
                for k, r in enumerate(e['roles']):
                    meta, _ = _span(r['start'], r['end'])
                    if card is not None:
                        s.pop(f'<circle cx="{X + 54}" cy="{ry - 5}" r="5" fill="var(--bg)" stroke="var(--muted)" stroke-width="2"/>', X + 49, ry - 10, 10, 10, dep=card)
                    T(TX, ry, r['title'], 14.5, 700, 'ink', 'card')
                    T(TX, ry + 20, f"{e['type']} · {meta}", 13, 500, 'muted', 'card')
                    by = ry + 48
                    for t in r['bullets']:
                        T(TX, by, '•', 13.5, 800, 'muted', 'card')
                        T(TX + 14, by, t, 13.5, 500, 'ink', 'card')
                        by += 22
                    last_dot = ry - 5
                    ry = by + 14
                if card is not None:
                    s.box(X + 53, first_dot, 2, last_dot - first_dot, r=1, fill='line', dep=card)
                T(TX, ry - 6, 'Skills: ' + e['skills'], 12.5, 600, 'muted', 'card')
                y = ry + 18
        return y - 2

    h = draw(None) - 24
    card = s.box(X, 24, W, h, r=24, fill='card', stroke='line', shadow=True)
    draw(card)
    s.h = h + 48
    return s


# ============================================================================== impact
def impact():
    s = Scene('impact', 900, 200, cursors=2, target=3.2, hold=12, label='Impact: 40% fewer transaction errors, 35% lower UI latency, 40% less dev effort, 130+ Serotask tools')
    data = [('40%', 'Fewer transaction', 'errors (REST APIs)', 'card', 'accent', 'muted'),
            ('35%', 'Lower UI latency', '(zone-less patterns)', 'card', 'accent', 'muted'),
            ('40%', 'Less effort for new', 'dashboard modules', 'card', 'accent', 'muted'),
            ('130+', 'Online tools built', 'in Serotask', 'card', 'accent', 'muted')]
    x = 24
    for big, l1, l2, fill, c1, c2 in data:
        bgc = {'blue': '#2b59ff', 'hi': '#ffd23f', 'black': '#0e0e10'}.get(fill, fill)
        card = s.box(x, 24, 202, 152, r=26, fill=fill, stroke='line' if fill in ('card', 'black') else None, shadow=(fill == 'card'))
        s.text(x + 22, 92, big, 52, 800, c1, bgc, dep=card)
        s.text(x + 22, 124, l1, 14, 700, 'ink', bgc, dep=card)
        s.text(x + 22, 144, l2, 13, 500, c2, bgc, dep=card)
        x += 202 + 17
    return s


# ============================================================================== projects
PROJECTS = [
    ('Jul 2026 - Present', 'Serotask · Creator', 'All-in-one online tools: PDF, image, developer tools, canvas, QR code', 'PDF · Image · Dev · Canvas · QR'),
    ('Feb 2026 - Present', 'Axis Bank · Dealer Portal', 'Dealer registration, verification and group/entity management', 'Angular · Spring Boot · Steppers'),
    ('Dec 2025 - Present', 'ADCB Bank · LOS', 'Stepper loan flow, document upload, validation, status tracking', 'Angular · Spring Boot APIs'),
    ('Sep 2024 - Aug 2025', 'Fintech Platform', 'AePS, DMT, recharges, bill payments, loans, insurance', 'Java · Angular Material · Payments'),
    ('Apr 2022 - Apr 2024', 'HDFC Loan Applications', 'Loan applications referred to HDFC Bank via Jan Samarth portal', 'TypeScript · Angular Material'),
    ('Apr 2022 - Apr 2024', 'Admin Portal · Eazycool', 'Redmil admin portal and the Eazycool paint protection film site', 'Angular · HTML · CSS · JS'),
]


def projects():
    s = Scene('projects', 900, 480, cursors=4, target=5.0, hold=12, label='Selected projects: Serotask, Axis Bank Dealer Onboarding, ADCB LOS, Fintech Platform, HDFC Loan Applications, Admin Portal')
    cw, ch, gap = 272, 204, 18
    for i, (date, title, desc, tech) in enumerate(PROJECTS):
        cx = 24 + (i % 3) * (cw + gap)
        cy = 24 + (i // 3) * (ch + gap)
        card = s.box(cx, cy, cw, ch, r=22, fill='card', stroke='line', shadow=True)
        s.box(cx, cy + 22, 4, 20, r=2, fill='accent', dep=card)
        s.text(cx + 22, cy + 38, date.upper(), 10.5, 700, 'accent', 'card', dep=card)
        s.text(cx + 22, cy + 68, title, 16.5, 800, 'ink', 'card', dep=card)
        s.rich(cx + 22, cy + 98, [(desc, 400, 'muted')], size=13, maxw=cw - 44, line_h=19, bg='card', dep=card)
        tx = cx + 22
        for t in tech.split(' · ')[:3]:
            w = measure(t, 11, 600) + 20
            if tx + w > cx + cw - 22:
                break
            chip(s, tx, cy + ch - 44, t, dep=card, size=11, h=24, padx=10, weight=600)
            tx += w + 6
    return s


# ============================================================================== npm packages
def tools():
    s = Scene('tools', 900, 386, cursors=3, target=4.4, hold=12, label='Serotask npm packages: angular-loader, angular-toaster, ngx-qr, ngx-bg-remover')
    pk = [('@serotask/angular-loader', 'Angular loader', '20 animations · HTTP interceptor · SSR-safe', 'npm · v1.0.0'),
          ('@serotask/angular-toaster', 'Toast notifications', '4 types · 6 positions · Queue · Signals · SSR-safe', 'npm · v1.0.0'),
          ('@serotask/ngx-qr', 'QR generator and scanner', 'Angular · React · Next.js · Zero dependencies · Styled QR', 'npm · v0.0.2'),
          ('@serotask/ngx-bg-remover', 'In-browser background remover', 'Runs in the browser · No server · No API key · Headless', 'npm · Published')]
    for i, (name, tag, feats, badge) in enumerate(pk):
        x = 24 + (i % 2) * 438
        y = 24 + (i // 2) * 178
        card = s.box(x, y, 414, 160, r=22, fill='card', stroke='line', shadow=True)
        s.pop('<g><rect x="%d" y="%d" width="34" height="34" rx="9" fill="#cb3837"/><path d="M%d %dh18v18h-6v-12h-6v12h-6z" fill="#fff"/></g>' % (x + 24, y + 22, x + 32, y + 30), x + 24, y + 22, 34, 34, dep=card)
        s.text(x + 70, y + 44, name, 13.5, 700, 'accent', 'card', dep=card, mono=True)
        bw = measure(badge, 11, 700) + 22
        b = s.box(x + 414 - bw - 22, y + 28, bw, 26, r=13, fill='soft', dep=card)
        s.text(x + 414 - bw - 22 + 11, y + 45, badge, 11, 700, 'ink', 'soft', dep=b)
        s.text(x + 24, y + 98, tag, 18, 800, 'ink', 'card', dep=card)
        s.rich(x + 24, y + 130, [(feats, 400, 'muted')], size=13, maxw=366, line_h=20, bg='card', dep=card)
    return s


# ============================================================================== education
def education():
    s = Scene('education', 900, 180, label='Education: Bachelor of Computer Applications, Singhania University')
    card = s.box(24, 24, 852, 132, r=22, fill='card', stroke='line', shadow=True)
    s.pop(f'<g><rect x="52" y="64" width="52" height="52" rx="10" fill="var(--blue)"/><path d="M62 86l16-8 16 8-16 8zM67 92v8c4 4 12 4 16 0v-8" fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/></g>', 52, 64, 52, 52, dep=card)
    s.text(124, 74, 'Singhania University', 17, 700, 'ink', 'card', dep=card)
    s.text(124, 97, 'Bachelor of Computer Applications, Computer Software Engineering', 14, 500, 'ink', 'card', dep=card)
    s.text(124, 118, 'Jul 2019 – Jun 2021', 13, 500, 'muted', 'card', dep=card)
    s.text(124, 137, 'Grade: 72%', 13, 500, 'muted', 'card', dep=card)
    return s


# ============================================================================== footer
def footer():
    s = Scene('footer', 900, 200, cursors=2, target=3.0, hold=12, label='Let\'s connect')
    card = s.box(24, 24, 852, 152, r=32, fill='blue')
    s.shape('<circle cx="800" cy="150" r="120" fill="#fff" fill-opacity=".10"/><circle cx="800" cy="150" r="80" fill="#fff" fill-opacity=".10"/>', 680, 30, 196, 146, dep=card)
    s.text(60, 92, "Let's connect.", 40, 800, 'white', '#2b59ff', dep=card)
    s.text(62, 126, 'Angular · Java · Spring Boot · Applied AI', 16, 600, '#dfe6ff', '#2b59ff', dep=card)
    return s


# ============================================================================== divider
def divider():
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="22" viewBox="0 0 900 22" role="presentation" aria-hidden="true">'
            '<style>svg{--line:#d9d5ca}@media (prefers-color-scheme:dark){svg{--line:#2a2a30}}</style>'
            '<rect x="24" y="10.2" width="852" height="1.6" rx=".8" fill="var(--line)"/></svg>')

if __name__ == '__main__':
    for fname, num, title, tag in SECTIONS:
        write(f'{fname}.svg', section(num, title, tag))
    write('hero.svg', hero())
    write('about-card.svg', about())
    write('skills.svg', skills())
    write('experience-v2.svg', experience())
    write('impact.svg', impact())
    write('projects.svg', projects())
    write('tools.svg', tools())
    write('education.svg', education())
    write('footer.svg', footer())
    with open(os.path.join(OUT, 'divider.svg'), 'w', encoding='utf-8') as f:
        f.write(divider())
    print('divider.svg')
