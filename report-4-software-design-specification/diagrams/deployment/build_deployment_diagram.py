"""Build the IELTSPath UML deployment diagram as SVG, draw.io and PNG.

Facts come from the backend production setup: docker-compose.prod.yml, Caddyfile,
.github/workflows (ci, images, deploy) and scripts/production/backup.py, plus the
web (vercel.json) and mobile (eas.json) build settings.
"""
import html
import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent
NAME = 'deployment-overview'
W, H = 1280, 800
FONT = 'Helvetica, Arial, sans-serif'
D = 10  # depth of the 3D node box

BLUE = ('#dae8fc', '#6c8ebf')
GREEN = ('#d5e8d4', '#82b366')
YELLOW = ('#fff2cc', '#d6b656')
GREY = ('#f5f5f5', '#666666')
PURPLE = ('#e1d5e7', '#9673a6')
ORANGE = ('#ffe6cc', '#d79b00')
RED = ('#f8cecc', '#b85450')

svg = []      # SVG fragments
cells = []    # draw.io cells
_id = [1]


def nid():
    _id[0] += 1
    return f'c{_id[0]}'


def text(x, y, s, size=12, weight=400, anchor='middle', style='normal', colour='#1a1a1a'):
    svg.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
               f'font-style="{style}" text-anchor="{anchor}" fill="{colour}">{html.escape(s)}</text>')


def drawio_box(x, y, w, h, label, fill, stroke, shape='rect', dashed=False, align='center', valign='middle'):
    style = {'rect': 'rounded=0;', 'node': 'shape=cube;size=10;flipH=1;', 'artifact': 'shape=note;size=10;'}[shape]
    style += (f'whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};fontFamily=Helvetica;fontSize=11;'
              f'align={align};verticalAlign={valign};{"dashed=1;" if dashed else ""}')
    cells.append(f'<mxCell id="{nid()}" value="{html.escape(label)}" style="{style}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y - (D if shape == "node" else 0)}" width="{w + (D if shape == "node" else 0)}" '
                 f'height="{h + (D if shape == "node" else 0)}" as="geometry"/></mxCell>')


def node(x, y, w, h, stereo, name, colours, sub=None):
    """UML node: a 3D box with the stereotype and name at the top."""
    fill, stroke = colours
    svg.append(f'<polygon points="{x},{y} {x + D},{y - D} {x + w + D},{y - D} {x + w},{y}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
    svg.append(f'<polygon points="{x + w},{y} {x + w + D},{y - D} {x + w + D},{y + h - D} {x + w},{y + h}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="{stroke}" stroke-width="1.5"/>')
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{40 if sub is None else 52}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
    text(x + w / 2, y + 16, f'«{stereo}»', 11, style='italic')
    text(x + w / 2, y + 33, name, 13, 700)
    if sub:
        text(x + w / 2, y + 47, sub, 11, colour='#333333')
    label = f'«{stereo}»<br><b>{html.escape(name)}</b>' + (f'<br>{html.escape(sub)}' if sub else '')
    drawio_box(x, y, w, h, label, fill, stroke, 'node', valign='top')


def env(x, y, w, h, name, colours, dashed=False, title_x=10):
    """Execution environment or group: a plain frame with its name at the top left (title_x moves it right)."""
    fill, stroke = colours
    dash = ' stroke-dasharray="6 4"' if dashed else ''
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="{stroke}" stroke-width="1.3"{dash}/>')
    text(x + title_x, y + 17, name, 12, 700, 'start')
    drawio_box(x, y, w, h, f'<b>{html.escape(name)}</b>', '#ffffff', stroke, dashed=dashed, align='left', valign='top')


def box(x, y, w, h, lines, colours, stereo=None, dashed=False, artifact=False):
    """A component inside a node: a container or an artifact (folded corner)."""
    fill, stroke = colours
    dash = ' stroke-dasharray="6 4"' if dashed else ''
    if artifact:
        svg.append(f'<path d="M{x} {y}H{x + w - 12}L{x + w} {y + 12}V{y + h}H{x}Z" fill="{fill}" stroke="{stroke}" stroke-width="1.3"{dash}/>')
        svg.append(f'<path d="M{x + w - 12} {y}V{y + 12}H{x + w}" fill="none" stroke="{stroke}" stroke-width="1.3"/>')
    else:
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.3"{dash}/>')
    rows = ([('«' + stereo + '»', 10, 400, 'italic')] if stereo else []) + \
           [(lines[0], 12, 700, 'normal')] + [(s, 11, 400, 'normal') for s in lines[1:]]
    total = sum(r[1] + 3 for r in rows)
    cy = y + (h - total) / 2 + rows[0][1]
    for s, size, weight, style in rows:
        text(x + w / 2, cy, s, size, weight, style=style)
        cy += size + 3
    label = (f'<i>«{stereo}»</i><br>' if stereo else '') + f'<b>{html.escape(lines[0])}</b>' + \
        ''.join(f'<br>{html.escape(s)}' for s in lines[1:])
    drawio_box(x, y, w, h, label, fill, stroke, 'artifact' if artifact else 'rect', dashed)


def arrow(points, colour='#333333', label=None, lx=None, ly=None, dashed=False, anchor='middle'):
    d = 'M' + ' L'.join(f'{px},{py}' for px, py in points)
    dash = ' stroke-dasharray="6 4"' if dashed else ''
    svg.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="1.5"{dash} marker-end="url(#m{colour[1:]})"/>')
    if label:
        text(lx, ly, label, 11, 400, anchor, colour='#1a1a1a')
    pts = ''.join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in points[1:-1])
    (sx, sy), (ex, ey) = points[0], points[-1]
    cells.append(f'<mxCell id="{nid()}" value="{html.escape(label or "")}" style="endArrow=block;endFill=1;html=1;'
                 f'strokeColor={colour};fontSize=11;rounded=0;{"dashed=1;" if dashed else ""}" edge="1" parent="1">'
                 f'<mxGeometry relative="1" as="geometry"><mxPoint x="{sx}" y="{sy}" as="sourcePoint"/>'
                 f'<mxPoint x="{ex}" y="{ey}" as="targetPoint"/><Array as="points">{pts}</Array></mxGeometry></mxCell>')


# ---- Client side and hosting (top row) ---------------------------------------------------
node(40, 40, 200, 150, 'cloud', 'Static Web Hosting', BLUE, 'Vercel')
box(60, 112, 160, 60, ['Web build', 'dist/ (HTML, JS, CSS)'], ('#ffffff', '#6c8ebf'), 'artifact', artifact=True)

node(320, 40, 300, 150, 'device', 'User Computer', BLUE)
env(335, 88, 270, 90, 'Web browser', BLUE)
box(350, 112, 240, 56, ['IELTSPath Web', 'React SPA · Vite · TypeScript'], ('#ffffff', '#6c8ebf'), 'artifact', artifact=True)

node(660, 40, 300, 150, 'device', 'Mobile Phone', BLUE, 'Android / iOS')
box(680, 104, 260, 68, ['IELTSPath Mobile', 'React Native · Expo', 'built with EAS'], ('#ffffff', '#6c8ebf'), 'artifact', artifact=True)

node(1010, 40, 230, 150, 'cloud', 'GitHub', PURPLE)
box(1025, 86, 200, 38, ['GitHub Actions', 'CI · Images · Deploy'], ('#ffffff', '#9673a6'))
box(1025, 142, 200, 38, ['GHCR', '12 service images, tag = commit'], ('#ffffff', '#9673a6'))
arrow([(1125, 124), (1125, 142)], '#9673a6')

# ---- Production server -----------------------------------------------------------------------
node(40, 260, 920, 500, 'device', 'Production Server', GREEN, 'Linux · one machine')
# Name starts right of the two client arrows that enter caddy from above.
env(55, 322, 890, 425, 'Docker Compose · network codebase-network', GREEN, title_x=165)

box(75, 352, 190, 66, ['caddy', 'Caddy 2.10 · ports 80, 443', 'HTTPS, the only public entry'], ('#ffffff', '#82b366'), 'container')
box(320, 352, 190, 66, ['api-gateway', 'Spring Cloud Gateway', 'port 8080'], ('#ffffff', '#82b366'), 'container')
box(565, 352, 170, 66, ['config-server', 'Spring Cloud Config'], ('#ffffff', '#82b366'), 'container')
box(755, 352, 170, 66, ['eureka-server', 'service discovery'], ('#ffffff', '#82b366'), 'container')

env(70, 440, 860, 140, 'Business services · 9 containers, each with its own database role', GREEN, dashed=True)
SERVICES = ['user-service', 'content-service', 'library-service', 'assessment-service', 'access-service',
            'learning-service', 'game-service', 'notification-service', 'community-service']
for i, s in enumerate(SERVICES):
    row, col = divmod(i, 5)
    box(85 + col * 168 + (84 if row else 0), 468 + row * 54, 156, 44, [s], ('#ffffff', '#82b366'))

box(75, 620, 270, 70, ['postgres', 'PostgreSQL · 9 databases', 'volume postgres-data'], YELLOW, 'container')
box(365, 620, 190, 70, ['rabbitmq', 'RabbitMQ · events', 'volume rabbitmq-data'], YELLOW, 'container')
box(575, 620, 170, 70, ['redis', 'Redis · cache', 'volume redis-data'], YELLOW, 'container')
box(765, 620, 160, 70, ['Observability', 'Prometheus · Loki', 'Tempo · Grafana'], GREY, 'optional', dashed=True)
text(500, 727, 'Every container runs as a non-root user with a memory limit and restarts by itself; '
     'each receives only its own environment file.', 11, style='italic', colour='#333333')

# ---- Right column: backup and external services ----------------------------------------------
node(1010, 260, 230, 140, 'device', 'Backup Machine', ORANGE, 'encrypted disk')
text(1125, 340, 'nightly 02:15 UTC and before', 11)
text(1125, 355, 'each release: 9 databases', 11)
text(1125, 370, '+ environment files', 11)
text(1125, 387, 'keeps 7 daily + 4 weekly', 11)

node(1010, 430, 230, 330, 'cloud', 'External Services', GREY)
EXTERNAL = ['LLM Provider', 'Azure Speech', 'Supabase Storage', 'Google Identity', 'Email Service (SMTP)',
            'Firebase Cloud Messaging', 'YouTube']
for i, s in enumerate(EXTERNAL):
    box(1030, 480 + i * 39, 190, 31, [s], ('#ffffff', '#666666'))

# ---- Connections -----------------------------------------------------------------------------
arrow([(335, 140), (240, 140)], '#6c8ebf', 'load app', 288, 133)
arrow([(400, 190), (400, 222), (150, 222), (150, 352)], '#6c8ebf')
arrow([(740, 190), (740, 234), (190, 234), (190, 352)], '#6c8ebf', 'HTTPS :443 · REST and WebSocket', 560, 228)
arrow([(265, 385), (320, 385)], '#82b366', ':8080', 292, 378)
arrow([(415, 418), (415, 440)], '#82b366')
arrow([(210, 580), (210, 620)], '#d6b656', 'JDBC', 218, 604, anchor='start')
arrow([(460, 580), (460, 620)], '#d6b656', 'AMQP', 468, 604, anchor='start')
arrow([(660, 580), (660, 620)], '#d6b656', 'Redis', 668, 604, anchor='start')
arrow([(930, 510), (1010, 510)], '#666666', 'HTTPS', 990, 503)
arrow([(960, 320), (1010, 320)], '#d79b00', 'SSH', 985, 313)
arrow([(1060, 190), (1060, 240), (900, 240), (900, 260)], '#9673a6', 'SSH deploy, pull images', 975, 233)

# ---- Write SVG, HTML, draw.io, PNG -----------------------------------------------------------
colours = ['#333333', '#6c8ebf', '#82b366', '#d6b656', '#666666', '#d79b00', '#9673a6']
markers = ''.join(f'<marker id="m{c[1:]}" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="8" refX="9" refY="4" '
                  f'orient="auto"><polygon points="0 0, 10 4, 0 8" fill="{c}"/></marker>' for c in colours)
doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{markers}</defs>'
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>' + ''.join(svg) + '</svg>')
(HERE / f'{NAME}.svg').write_text(doc, encoding='utf-8')

page = (f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;padding:0;background:#fff}}'
        f'svg{{display:block;width:{W}px;height:{H}px}}</style></head><body>{doc}</body></html>')
(HERE / f'{NAME}.html').write_text(page, encoding='utf-8')

drawio = ('<mxfile host="app.diagrams.net"><diagram name="Deployment"><mxGraphModel dx="1280" dy="800" grid="0" '
          f'page="1" pageWidth="{W}" pageHeight="{H}"><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
          + ''.join(cells) + '</root></mxGraphModel></diagram></mxfile>')
(HERE / f'{NAME}.drawio').write_text(drawio, encoding='utf-8')

edge = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
subprocess.run([edge, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
                f'--window-size={W},{H}', f'--screenshot={HERE / (NAME + ".png")}',
                (HERE / f'{NAME}.html').as_uri()], check=True, capture_output=True)
print('done')
