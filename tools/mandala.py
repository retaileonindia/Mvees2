import math, os
C = 500
def pol(r, a): return C + r*math.cos(a), C + r*math.sin(a)
def petals(n, r0, r1, w, off=0):
    out = []
    for i in range(n):
        a = 2*math.pi*i/n + off
        x0, y0 = pol(r0, a); x1, y1 = pol(r1, a)
        ca, cb = pol((r0+r1)/2, a - w), pol((r0+r1)/2, a + w)
        out.append(f'M{x0:.1f} {y0:.1f}Q{ca[0]:.1f} {ca[1]:.1f} {x1:.1f} {y1:.1f}Q{cb[0]:.1f} {cb[1]:.1f} {x0:.1f} {y0:.1f}Z')
    return f'<path d="{"".join(out)}"/>'
def dots(n, r, s):
    return ''.join(f'<circle cx="{pol(r,2*math.pi*i/n)[0]:.1f}" cy="{pol(r,2*math.pi*i/n)[1]:.1f}" r="{s}"/>' for i in range(n))
def rays(n, r0, r1):
    return '<path d="' + ''.join(f'M{pol(r0,2*math.pi*i/n)[0]:.1f} {pol(r0,2*math.pi*i/n)[1]:.1f}L{pol(r1,2*math.pi*i/n)[0]:.1f} {pol(r1,2*math.pi*i/n)[1]:.1f}' for i in range(n)) + '"/>'
def arcs(n, r, rr):
    out=[]
    for i in range(n):
        a=2*math.pi*i/n; b=2*math.pi*(i+1)/n
        x0,y0=pol(r,a); x1,y1=pol(r,b)
        out.append(f'M{x0:.1f} {y0:.1f}A{rr} {rr} 0 0 1 {x1:.1f} {y1:.1f}')
    return f'<path d="{"".join(out)}"/>'
ring = lambda r: f'<circle cx="{C}" cy="{C}" r="{r}"/>'
outer = ''.join([ring(490), ring(482), dots(96, 470, 1.6), arcs(48, 452, 40), ring(436), petals(32, 330, 432, .07), petals(32, 340, 420, .05, math.pi/32), ring(326)])
inner = ''.join([rays(120, 250, 322), ring(248), petals(16, 150, 246, .16), petals(16, 170, 236, .1, math.pi/16), dots(48, 140, 1.4), ring(130)])
core = ''.join([petals(8, 40, 126, .35), petals(8, 50, 110, .2, math.pi/8), ring(36), ring(22), dots(12, 29, 1.2)])
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" fill="none" stroke="#DAD5CB" stroke-width="1">
<style>.a{{transform-origin:500px 500px;animation:t 180s linear infinite}}.b{{transform-origin:500px 500px;animation:t 240s linear infinite reverse}}circle[r="1.6"],circle[r="1.4"],circle[r="1.2"]{{fill:#DAD5CB;stroke:none}}@keyframes t{{to{{transform:rotate(360deg)}}}}@media (prefers-reduced-motion:reduce){{.a,.b{{animation:none}}}}</style>
<g class="a">{outer}</g><g class="b">{inner}</g><g class="a">{core}</g></svg>'''
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'img', 'mandala.svg')
open(p, 'w').write(svg); print(len(svg))
