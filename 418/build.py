#!/usr/bin/env python3
"""Patrick & Kellie Dolan, Thu March 25 2027: one-route map-led scroll story (shibuya-walk/shiori style).
python3 build.py -> index.html   (CSS in style.css, map code in map.js)
DEVBAR=True shows the PC/phone toggle on the public URL while Yuuki reviews. Set False before sending to the Dolans."""
import json
DEVBAR = True

gm = lambda q: 'https://www.google.com/maps/search/?api=1&query=' + q.replace(' ', '+')
A = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def links(*ls): return '<ul class="links">' + ''.join('<li>' + A(u, t) + '</li>' for t, u in ls) + '</ul>'
def pts(*ps): return '<ul class="pts">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in ps) + '</ul>'
def nums(*ns): return '<dl class="nums">' + ''.join(f'<div><dt>{a}</dt><dd class="n">{b}</dd><dd class="s">{c}</dd></div>' for a, b, c in ns) + '</dl>'
def ph(src, alt): return f'<div class="ph"><img src="{src}" alt="{alt}"></div>'
def nxt(*rows): return '<div class="next"><p class="nl">Next</p>' + ''.join(f'<p>{r}</p>' for r in rows) + '</div>'

TH = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/'
IMG = dict(
    night=TH + '6/60/Sotokanda%2C_Akihabara_Electric_Town_at_night_20231114.png/960px-Sotokanda%2C_Akihabara_Electric_Town_at_night_20231114.png',
    mandarake='https://upload.wikimedia.org/wikipedia/commons/f/f8/Mandarake_Complex%2C_Akihabara.jpg',
    animate=TH + '4/4c/Animate_Akihabara_20250901_102509.jpg/960px-Animate_Akihabara_20250901_102509.jpg',
    potato=TH + 'c/c2/Akihabara_-_Super_Potato_Retro_Game_Shop.jpg/960px-Akihabara_-_Super_Potato_Retro_Game_Shop.jpg',
    gigo='https://upload.wikimedia.org/wikipedia/commons/thumb/Taito_Station_Akihabara.jpg/960px-Taito_Station_Akihabara.jpg')

# lat, lon, full name, short label, label side, time  (approximate, Akihabara is a 10-minute-wide district)
P = [None,
     (35.6984, 139.7731, 'Akihabara Station, Electric Town exit', 'Start', 'r', '17:30'),
     (35.6983, 139.7696, 'Mandarake Complex', 'Mandarake', 'r', '17:40'),
     (35.7020, 139.7716, 'Animate Akihabara', 'Animate', 'r', '18:30'),
     (35.6975, 139.7712, 'Super Potato', 'Super Potato', 'l', '19:15'),
     (35.6978, 139.7714, 'GiGO Akihabara', 'GiGO', 'r', '19:50')]

TT = [('17:30', 'Meet, Akihabara Station'), ('17:40', 'Mandarake Complex'), ('18:30', 'Animate Akihabara'),
      ('19:15', 'Super Potato'), ('19:50', 'GiGO, arcade and gacha'), ('20:20', 'Done, back at the station')]
tt = ''.join(f'<tr class="st-plain"><td class="v">{t}</td><td><span class="k">{k}</span></td></tr>' for t, k in TT)

def step(i, h, body):
    t = P[i][5]
    return f'<article class="step" data-i="{i}"><p class="no"><i>{i}</i>{t}</p><h2>{h}</h2>{body}</article>'

S = []
S.append(f'<article class="step" data-i="0"><p class="no"><i>0</i>The whole evening</p><h2>One route, <span class="l2">5:30pm to <em>8:30pm</em></span></h2>'
         '<p class="lead">Everything on foot, inside Akihabara: a huge secondhand shop for figures and manga, the main Animate for new-season merch, a retro game floor, and an arcade to finish on. Shops and game centers here stay open well past dark, so an evening works as well as a daytime visit for this list.</p>'
         f'<div class="tt"><p class="cap">The evening</p><table>{tt}</table></div>'
         + pts(('Good for', 'Figures and collectibles, manga back issues, official character goods, retro games, arcade games and capsule toys.'),
               ('Keep in mind', 'Times are approximate and can move on the day. Mandarake and Super Potato both close at 20:00, so those two come first.'))
         + links(('Open the whole route in Google Maps', 'https://www.google.com/maps/dir/?api=1&origin=Akihabara+Station&destination=GiGO+Akihabara&waypoints=Mandarake+Complex+Akihabara%7CAnimate+Akihabara&travelmode=walking')) + '</article>')
S.append(step(1, 'We meet at <em>the station</em>',
              '<p class="lead">I meet you at Akihabara Station, Electric Town exit, right in the middle of the shopping area. If it works better, I can instead meet you earlier at the cruise terminal and ride in with you, then we have the evening here once things open up. Let me know which terminal your ship uses once you have it, and whether you would rather start at the terminal or here.</p>'
              + nums(('Time', '17:30', 'Thursday, March 25'), ('Finish', '20:30', 'Akihabara'))
              + links(('Akihabara Station on Google Maps', gm('Akihabara Station Electric Town Exit')))
              + nxt('Walk 8 min')))
S.append(step(2, '<em>Mandarake Complex</em>', ph(IMG['mandarake'], 'The Mandarake Complex building in Akihabara')
              + '<p class="lead">Eight floors of secondhand figures, manga, cel art and collectibles, sorted by genre per floor. This is the best single stop for older and niche titles, so it is the place to actually find Dragon Ball and Rurouni Kenshin figures, and back volumes of Delicious in Dungeon or That Time I Got Reincarnated as a Slime. We take our time here since it rewards digging.</p>'
              + nums(('Open', '12:00 to 20:00', 'daily'))
              + links(('Mandarake on Google Maps', gm('Mandarake Complex Akihabara')), ('Official site', 'https://www.mandarake.co.jp/dir/cmp/index-en.html'))
              + nxt('Walk 10 min')))
S.append(step(3, '<em>Animate</em> Akihabara', ph(IMG['animate'], 'The Animate Akihabara store')
              + '<p class="lead">The main Animate store for official, brand-new merchandise: this season\'s goods for Solo Leveling, Slime, Dungeon Meshi and Blue Eye Samurai, plus Ghibli character goods on the general character floor. Mandarake is for digging, Animate is for what just came out.</p>'
              + nums(('Open', '10:00 to 21:00', 'daily'))
              + links(('Animate on Google Maps', gm('Animate Akihabara')), ('Official site', 'https://www.animate.co.jp/shop/akihabara/'))
              + nxt('Walk 10 min')))
S.append(step(4, '<em>Super Potato</em>', ph(IMG['potato'], 'The Super Potato retro game shop sign in Akihabara')
              + '<p class="lead">A retro game shop on the 3rd to 5th floors, Famicom and Super Famicom era, including the old Dragon Ball games. The 5th floor has a small retro arcade with cabinets you pay 100 yen to play. Worth it even just to see, win or lose.</p>'
              + nums(('Open', '11:00 to 20:00', 'daily'))
              + links(('Super Potato on Google Maps', gm('Super Potato Akihabara')), ('Official site', 'https://www.superpotato.com/shop/akihabara/'))
              + nxt('Walk 5 min')))
S.append(step(5, '<em>GiGO</em>, arcade and gacha, and done', ph(IMG['gigo'], 'A GiGO arcade building in Akihabara')
              + '<p class="lead">An arcade floor to finish on: UFO catcher claw machines (figures from most of the series on your list turn up as prizes), current fighting and rhythm games, and a wall of capsule toy machines for a gacha run. We are done here around 20:30, a short walk back to the station.</p>'
              + nums(('Open', '10:00 to 23:00', 'daily'))
              + links(('GiGO Akihabara on Google Maps', gm('GiGO Akihabara')))
              + nxt('Walk 3 min back to the station')))
ghibli = ('<section class="x"><p class="note" style="font-size:13px;color:var(--mute);margin-top:0"><b style="color:var(--ink)">On the Ghibli Museum:</b> tickets go on sale on the 10th of the previous month and sell out the same day, and Mitaka is about an hour from Akihabara each way. With one evening on the 25th, I would keep this route for Akihabara and leave the museum for a future, longer visit. If you would still like to try for tickets this time, let me know and I will send the exact steps.</p></section>')
credit_items = ['Sotokanda, Akihabara Electric Town at night.png by Phineyes, CC0', 'Mandarake Complex, Akihabara.jpg by street viewer, CC BY 2.0',
                'Animate Akihabara.jpg by Taufik, CC0', 'Akihabara - Super Potato Retro Game Shop.jpg by iqremix, CC BY-SA 2.0', 'Taito Station Akihabara.jpg by Carles Tomás Martí, CC BY 2.0']
credit = ('<footer class="credit"><p class="note" style="margin:0 0 10px">Times are approximate and can move on the day. Message Yuuki if you want to change anything.</p><details><summary>Photo credits</summary><ul>'
          + ''.join(f'<li>{c}</li>' for c in credit_items)
          + '</ul><p>Photos via Wikimedia Commons. Map: Tiles © Esri / © ' + A('https://www.openstreetmap.org/copyright', 'OpenStreetMap') + '</p></details></footer>')
dn = ''.join(f'<button type="button" class="dn" data-i="{i}" aria-label="{"The whole evening" if i == 0 else P[i][5]}">{i}</button>' for i in range(len(P)))
head = ('<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light"><meta name="robots" content="noindex,nofollow"><title>Your evening in Tokyo</title>'
        '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@500;700;900&display=swap">'
        '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css"><script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script><style>' + open('style.css').read() + '</style></head><body>')
intro = ('<div class="wrap"><div class="mapbox"><div id="map" aria-label="Map of the evening"></div><p class="where"><small>Thu, March 25</small><b>The whole evening</b></p>'
         '<nav class="dial" aria-label="Switch stop"><button type="button" class="ar" data-d="-1" aria-label="Previous stop">&lsaquo;</button><div class="nums-r">' + dn + '</div><button type="button" class="ar" data-d="1" aria-label="Next stop">&rsaquo;</button></nav></div>'
         '<main class="story"><header class="intro"><p class="date">Thursday, March 25, 2027 · 17:30 to 20:30</p><h1>Your evening in Tokyo</h1><p class="who">Patrick &amp; Kellie, with Yuuki. Akihabara after dark: figures, manga, retro games, and an arcade.</p>'
         '<dl class="cn"><div><dt>Meet</dt><dd class="n">17:30</dd><dd class="s">Akihabara Station</dd></div><div><dt>Finish</dt><dd class="n">20:30</dd><dd class="s">Akihabara</dd></div></dl>'
         '<div class="tools"><a class="tool" href="dolan-akihabara-mar25.pdf" target="_blank" rel="noopener">Open the PDF (A4, 1 page)</a></div></header>')
js = ('<script>const LI=-1,LUNCH=[],WHOLE=["Thu, March 25","The whole evening"],DAYS=%s,P=%s,GEO=[[35.6984,139.7700,"Akihabara"]];'
      % (json.dumps(['The whole evening'] + [p[5] for p in P[1:]]), json.dumps([None] + [[p[0], p[1], p[2], p[3], p[4], 0] for p in P[1:]])))
js += open('map.js').read() + '</script>'
dev = '<script>window.DEVBAR_FORCE=innerWidth>=900</script><script src="devbar.js"></script>' if DEVBAR else '<script src="devbar.js"></script>'
open('index.html', 'w').write(head + intro + ''.join(S) + ghibli + credit + '</main></div>' + js + dev + '</body></html>')
