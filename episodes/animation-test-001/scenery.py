"""Original vector props and temporary goalkeeper for the penalty test."""
from random import Random
from math import sin, cos, pi

def svg(w,h,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'

def stadium():
    rng=Random(71)
    art = """<defs>
    <linearGradient id="sky" x2="0" y2="1"><stop stop-color="#091735"/><stop offset="1" stop-color="#4975a8"/></linearGradient>
    <linearGradient id="grass" x2="0" y2="1"><stop stop-color="#45c277"/><stop offset="1" stop-color="#087562"/></linearGradient>
    <radialGradient id="glow"><stop stop-color="#edffff"/><stop offset="1" stop-color="#70dfff" stop-opacity="0"/></radialGradient></defs>
    <path fill="url(#sky)" d="M0 0H640V600H0Z"/>
    <path fill="#122543" d="M0 204Q320 312 640 204V550H0Z"/>
    <path fill="none" stroke="#739fc7" stroke-width="5" d="M0 199Q320 307 640 199"/>
    <path fill="#fff" opacity=".09" d="M50 115L430 550H160Z M590 115L210 550H480Z"/>"""
    for x in (98,542):
        art+=f'<path stroke="#182747" stroke-width="13" d="M{x} 115v147"/><circle cx="{x}" cy="112" r="135" fill="url(#glow)"/>'
        art+=f'<g transform="translate({x} 112) rotate({10 if x<300 else -10})">'
        for i in range(-4,5):
            for j in range(-1,2):
                art+=f'<rect x="{i*13-5}" y="{j*14-5}" width="11" height="11" rx="3" fill="#fffde5"/>'
        art+='</g>'
    for row in range(15):
        for x in range(0,650,11):
            y=212+row*17+int(50*sin(x*pi/640))+rng.randrange(6)
            c=rng.choice(['#26466b','#6b97a9','#ffb342','#e4c9ae','#dd4c58','#2e5171','#456685'])
            art+=f'<path d="M{x} {y}v5" stroke="{c}" stroke-width="8" stroke-linecap="round"/>'
    art+='''<path fill="#1b3159" d="M0 309Q320 405 640 309v24Q320 429 0 333Z"/>
    <path stroke="#56d4dc" stroke-width="4" fill="none" d="M0 312Q320 408 640 312"/>
    <path fill="#202c52" d="M0 476h640v50H0Z"/>
    <path fill="url(#grass)" d="M0 520h640v540H0Z"/>
    <path fill="#004d50" opacity=".14" d="M0 543h640v34H0ZM0 624h640v61H0ZM0 762h640v95H0ZM0 980h640v80H0Z"/>
    <path stroke="#d1fadd" stroke-width="4" fill="none" opacity=".8" d="M0 541H640 M105 542L-30 718H670L535 542 M-80 901Q320 728 720 901"/>'''
    for x in range(0,640,34):
        art+=f'<path fill="#59daca" d="M{x} 485l15 12 -15 12h12l15 -12 -15 -12Z"/>'
    for _ in range(350):
        x,y=rng.randrange(640),rng.randrange(550,1060)
        art+=f'<path stroke="#b5ef90" opacity=".25" d="M{x} {y}l4 -2"/>'
    return svg(640,1060,art)

goal=svg(500,250,'''<defs><pattern id="mesh" width="18" height="18" patternUnits="userSpaceOnUse"><path d="M0 0L18 18M0 18L18 0" stroke="#fff" opacity=".78" stroke-width="1.4"/></pattern></defs>
<path fill="#103053" opacity=".34" d="M12 13H488V237H12Z"/>
<path fill="url(#mesh)" d="M12 13H488V237H12Z"/>
<path stroke="#accbd3" stroke-width="6" fill="none" d="M10 239L43 211H457L490 239M43 211V16M457 211V16"/>
<path stroke="#15344b" stroke-width="19" fill="none" d="M10 243V10H490V243"/>
<path stroke="white" stroke-width="13" fill="none" d="M10 243V10H490V243"/>''')

ball=svg(100,100,'''<circle cx="50" cy="50" r="47" stroke="#111a32" stroke-width="5" fill="#fffcf3"/>
<path fill="#172039" d="M50 29L70 44L62 66H38L30 44Z M30 8L50 16L70 8Q50 -2 30 8 M4 37L17 48L12 67L4 62Z M96 37L83 48L88 67L96 62Z M26 89L31 79H69L74 89Q50 105 26 89"/>
<path fill="none" stroke="#172039" stroke-width="3" d="M50 13V32M15 49L35 43M85 49L65 43M38 64L30 81M62 64L70 81"/>
<path fill="#152b4d" opacity=".2" d="M6 60Q62 95 94 32Q100 84 58 96Q21 102 6 60"/>''')

def keeper(face):
    mouth='M83 99Q100 88 117 99' if face=='ready' else 'M89 99a11 14 0 1 0 22 0a11 14 0 1 0 -22 0'
    brows='M52 51l34 9M148 51l-34 9' if face=='ready' else 'M51 48q15 -21 32 -7M149 48q-15 -21 -32 -7'
    r=8 if face=='ready' else 4
    return svg(200,300,f'''<g stroke="#1d1424" stroke-width="5" stroke-linejoin="round">
    <path fill="#192847" d="M43 197H157L175 272H131L103 237L72 272H27Z"/>
    <path fill="#fddb56" d="M26 258H72V286H5Q3 267 26 258M174 258H128V286H195Q197 267 174 258"/>
    <path fill="#ff5245" d="M40 134L71 112H129L160 134L149 216H51Z"/>
    <path fill="#962657" stroke="none" d="M50 171L150 198V213H53Z"/>
    <path stroke="#fff4cf" stroke-width="9" fill="none" d="M89 151l13 -6v40"/>
    <rect x="27" y="10" width="146" height="118" rx="45" fill="#f0a46b"/>
    <path fill="#55253a" d="M28 67Q0 18 54 10L140 6Q186 11 172 66L154 32Q102 45 55 31Z"/>
    <path d="{brows}" stroke-width="7"/>
    <path d="{mouth}" fill="#301425"/>
    </g>'''+''.join(f'<circle cx="{x}" cy="73" r="17" fill="white" stroke="#1d1424" stroke-width="3"/><circle cx="{x+3}" cy="73" r="{r}" fill="#191729"/>' for x in (69,131)))

glove=svg(70,155,'''<g stroke="#221934" stroke-width="5"><rect x="14" y="5" width="42" height="112" rx="20" fill="#ff5245"/><rect x="6" y="83" width="58" height="66" rx="23" fill="#fff9d9"/><path stroke="#f1b71b" stroke-width="10" d="M10 108H60"/></g>''')
burst=svg(200,200,'<path fill="#ffda35" stroke="#fffce3" stroke-width="5" d="M'+ ' '.join(f'{100+r*cos(i*pi/12):.1f},{100+r*sin(i*pi/12):.1f}' for i in range(24) for r in [96 if i%2==0 else 45])+'Z"/>')
