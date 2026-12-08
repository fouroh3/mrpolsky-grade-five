"""Round 8b: richer stage art for the six region-lab scenes (layers, lighting, texture, real subjects). One-shot, guarded by a marker."""
import pathlib
P = pathlib.Path(__file__).resolve().parent.parent / 'site/interactives/region-lab/index.html'
s = P.read_text()
if '/*ART*/' in s:
    print('already applied'); raise SystemExit
def rep(old, new, count=1):
    global s
    assert old in s, old[:60]
    s = s.replace(old, new, count)
def pine(x, y, h, c1='#1f4d34', c2='#143826'):
    w = h * .42
    return (f'<path d="M{x} {y - h:.0f} l{-w * .55:.0f} {h * .38:.0f} h{w * .22:.0f} l{-w * .38:.0f} {h * .3:.0f} h{w * .2:.0f} l{-w * .3:.0f} {h * .32:.0f} h{w * 1.62:.0f} '
            f'l{-w * .3:.0f} {-h * .32:.0f} h{w * .2:.0f} l{-w * .38:.0f} {-h * .3:.0f} h{w * .22:.0f}z" fill="{c1}"/><path d="M{x} {y - h:.0f} l{w * .55:.0f} {h * .38:.0f} h{-w * .22:.0f} l{w * .38:.0f} {h * .3:.0f} h{-w * .2:.0f} l{w * .3:.0f} {h * .32:.0f} h{-w * .81:.0f}z" fill="{c2}" opacity=".6"/>')
s = s.replace("var LABS={};", "var LABS={};/*ART*/", 1)

# ---------- 1. Cordillera ----------
rep('<stop offset="1" stop-color="#9ccbe8"/></linearGradient></defs><rect x="-100" y="-150" width="800" height="450" fill="url(#sk)"/>',
    '<stop offset="1" stop-color="#9ccbe8"/></linearGradient><linearGradient id="rock" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b7c6d3"/><stop offset=".55" stop-color="#788ea0"/><stop offset="1" stop-color="#4a5e71"/></linearGradient>'
    '<linearGradient id="grd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2f6b3a"/><stop offset=".38" stop-color="#4d8040"/><stop offset=".62" stop-color="#c8b078"/><stop offset="1" stop-color="#d9c188"/></linearGradient>'
    '<radialGradient id="glow" cx=".85" cy=".1" r=".6"><stop offset="0" stop-color="#fff3c4" stop-opacity=".85"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></radialGradient></defs>'
    '<rect x="-100" y="-150" width="800" height="450" fill="url(#sk)"/><rect x="-100" y="-150" width="800" height="450" fill="url(#glow)"/>'
    '<path d="M-100,250 L-30,200 L30,232 L100,182 L175,236 L250,196 L330,234 L420,178 L510,232 L585,196 L700,238 V260 H-100Z" fill="#8aa3b8" opacity=".5"/>'
    '<path d="M-100,250 L-50,222 L10,244 L90,214 L170,246 L260,220 L360,248 L470,226 L560,250 L700,228 V260 H-100Z" fill="#6f8aa0" opacity=".55"/>')
rep('<path id="mt" fill="#6f8798"/><path id="cap" fill="#fff"/>',
    '<path d="M130,250 H700 V400 H130Z" fill="url(#grd)"/><path d="M130,300 H700 V400 H130Z" fill="#000" opacity=".16"/>'
    '<path d="M130,250 q80,6 170,-2 t200,2 t200,-2 V258 H130Z" fill="#fff" opacity=".12"/>'
    '<path id="mt" fill="url(#rock)"/><path id="mtsh" fill="#18283a" opacity=".3"/><path id="rd" fill="none" stroke="#2c3e50" stroke-opacity=".35" stroke-width="2"/><path id="cap" fill="#fff"/><path id="capsh" fill="#c3d6e6" opacity=".85"/>'
    '<g>' + ''.join(pine(140 + i * 17 + (i % 3) * 5, 252 + (i % 2) * 3, 26 + (i * 7) % 20) for i in range(8)) + ''.join(pine(500 + i * 38, 252, 14 + (i * 5) % 8, '#6b7d3f', '#53642f') for i in range(5)) + '</g>')
rep("$('mt').setAttribute('d','M130,250 L'+px+','+py+' L470,250 L700,250 L700,400 L130,400Z');",
    "$('mt').setAttribute('d','M130,250 L'+(px-40)+','+(py+h*.35)+' L'+(px-14)+','+(py+h*.28)+' L'+px+','+py+' L'+(px+30)+','+(py+h*.4)+' L'+(px+58)+','+(py+h*.33)+' L470,250Z');"
    "$('mtsh').setAttribute('d','M'+px+','+py+' L'+(px+30)+','+(py+h*.4)+' L'+(px+58)+','+(py+h*.33)+' L470,250 L'+(px+8)+',250Z');"
    "$('rd').setAttribute('d',h>20?'M'+(px-30)+','+(py+h*.4)+' L'+(px-60)+','+(250-h*.18)+' M'+(px+10)+','+(py+h*.3)+' L'+(px-4)+',250 M'+(px+40)+','+(py+h*.5)+' L'+(px+76)+','+(250-h*.2):'');"
    "$('capsh').setAttribute('d',v>2000?'M'+(px+2)+','+(py+2)+' L'+(px+22)+','+(py+34)+' L'+(px+10)+','+(py+28)+' L'+(px+2)+','+(py+40)+'Z':'');")
rep("$('cap').setAttribute('d',v>2800?'M'+(px-20)+','+(py+22)+' L'+px+','+py+' L'+(px+20)+','+(py+22)+' L'+(px+8)+','+(py+17)+' L'+px+','+(py+26)+' L'+(px-8)+','+(py+17)+'Z':'');",
    "$('cap').setAttribute('d',v>2000?'M'+(px-26)+','+(py+34)+' L'+(px-14)+','+(py+28)+' L'+px+','+py+' L'+(px+2)+','+(py+40)+' L'+(px-8)+','+(py+26)+' L'+(px-16)+','+(py+38)+'Z':'');")

# ---------- 2. Plains ----------
rep('<circle id="sun" r="22" fill="#ffe27a"/><rect id="gr" x="-100" y="190" width="800" height="210"/>',
    '<circle id="sun" r="22" fill="#ffe27a"/><path d="M-100,196 Q60,176 200,192 T420,186 T700,194 V215 H-100Z" fill="#6f8a60" opacity=".55"/><path d="M-100,204 Q100,190 260,202 T520,198 T700,204 V225 H-100Z" fill="#587a4a" opacity=".7"/>'
    '<g fill="#2e5a32">' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [(470, 190, 9), (484, 187, 11), (500, 191, 8), (580, 194, 7), (592, 191, 9)]) + '</g>'
    '<rect id="gr" x="-100" y="190" width="800" height="210"/><path d="M-100,215 H700 M-100,250 H700 M-100,295 H700 M-100,355 H700" stroke="#000" stroke-opacity=".12" stroke-width="3"/>'
    '<path d="M300,400 L318,205 L324,205 L360,400Z" fill="#a98a5a" opacity=".55"/>')
rep('<rect x="500" y="110" width="30" height="80" fill="#f3efe4"/><path d="M495,110 l20,-24 l20,24z" fill="#b91c1c"/>',
    '<rect x="498" y="108" width="34" height="84" fill="#f3efe4"/><rect x="498" y="108" width="12" height="84" fill="#000" opacity=".08"/><path d="M493,108 l22,-26 l22,26z" fill="#b91c1c"/><rect x="505" y="150" width="9" height="42" fill="#7a5a2c"/><rect x="532" y="150" width="46" height="42" fill="#e5dcc6"/><path d="M528,150 l27,-18 l27,18z" fill="#9b2c1c"/><rect x="548" y="164" width="14" height="28" fill="#6b4f2a"/><text x="515" y="100" font-size="9" font-weight="800" fill="#7a1a10" text-anchor="middle" font-family="Georgia,serif" opacity="0">.</text>')

# ---------- 3. Shield ----------
rep('<rect x="-100" y="200" width="800" height="200" fill="#8d7d78"/><path id="soil" fill="#6b4f2a"/>',
    '<defs><linearGradient id="gran" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a7928c"/><stop offset="1" stop-color="#6e5f5a"/></linearGradient><linearGradient id="icg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#bfe0f4"/></linearGradient></defs>'
    '<rect x="-100" y="200" width="800" height="200" fill="url(#gran)"/>'
    '<g stroke="#3d322f" stroke-opacity=".28" stroke-width="2" fill="none"><path d="M-100,240 Q100,225 250,246 T600,236 T800,248"/><path d="M-100,280 Q120,262 300,288 T650,276 T800,290"/><path d="M-100,325 Q90,310 260,332 T600,322 T800,334"/><path d="M40,200 L120,400 M330,200 L420,400 M520,200 L560,400" stroke-opacity=".14"/></g>'
    '<g fill="#e7b6a0" opacity=".5">' + ''.join(f'<circle cx="{(i * 61) % 600}" cy="{215 + (i * 37) % 170}" r="{2 + i % 3}"/>' for i in range(46)) + '</g>'
    '<g stroke="#4c3d39" stroke-opacity=".55" stroke-width="1.5"><path d="M30,214 l60,-2 M110,228 l70,3 M360,216 l80,-3 M470,236 l60,2"/></g>'
    '<path id="soil" fill="#6b4f2a"/>')
rep('<path id="icep" fill="#eaf6ff" stroke="#bcdcf0" stroke-width="3"/>', '<path id="icep" fill="url(#icg)" stroke="#a7cde6" stroke-width="3"/><g id="cracks" stroke="#7fb2d4" stroke-width="2" fill="none" opacity=".8"></g>')
rep("$('icep').setAttribute('d',ice?",
    "$('cracks').innerHTML=ice?'<path d=\"M80,'+(v==1?60:110)+' l14,26 l-8,22 M230,'+(v==1?44:94)+' l-10,30 l12,24 M420,'+(v==1?54:104)+' l12,24 l-6,30 M520,'+(v==1?58:108)+' l-12,22\"/>':'';$('icep').setAttribute('d',ice?")
rep('fill="#1d4d3a"/>\'}', 'fill="#1d4d3a"/><path d="M\'+x+\',\'+(v==0?185:198)+\' l-10,0 l10,-34z" fill="#0f3326" opacity=".55"/>\'}')

# ---------- 4. Great Lakes ----------
rep('<rect x="-100" y="-150" width="800" height="450" fill="#bfe0f3"/><g id="steps"></g>',
    '<defs><linearGradient id="gsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fb0dc"/><stop offset="1" stop-color="#d9eef9"/></linearGradient></defs><rect x="-100" y="-150" width="800" height="450" fill="url(#gsk)"/>'
    '<g fill="#7d93ab" opacity=".55"><rect x="360" y="40" width="22" height="120"/><rect x="384" y="70" width="26" height="90"/><rect x="412" y="20" width="14" height="140"/><rect x="428" y="60" width="30" height="100"/><path d="M419,20 l0,-34" stroke="#7d93ab" stroke-width="3"/><circle cx="419" cy="52" r="8"/></g>'
    '<g fill="#5b7088" opacity=".5"><rect x="470" y="86" width="24" height="74"/><rect x="496" y="64" width="18" height="96"/><rect x="516" y="96" width="30" height="64"/></g><g id="steps"></g><g id="gates"></g>')
rep("$('steps').innerHTML=s;",
    "$('steps').innerHTML=s;var gt='';for(i=1;i<8;i++){var gx=40+i*W-(i==0?200:0),gy=262-i*29;gt+='<rect x=\"'+(gx-3)+'\" y=\"'+(gy-14)+'\" width=\"6\" height=\"'+(414-gy)+'\" fill=\"#8e99a6\"/><rect x=\"'+(gx-6)+'\" y=\"'+(gy-16)+'\" width=\"12\" height=\"5\" fill=\"#5c6773\"/><path d=\"M'+(gx-3)+','+(gy-14)+' v-12 M'+(gx+3)+','+(gy-14)+' v-12\" stroke=\"#c9d1d9\" stroke-width=\"2\"/>'}$('gates').innerHTML=gt+'<path d=\"M-40,262 q30,-6 60,0 t60,0\" stroke=\"#fff\" stroke-opacity=\".5\" stroke-width=\"2\" fill=\"none\"/>';")
rep('<rect x="14" y="-18" width="38" height="18" fill="#f1f5f9"/><rect x="40" y="-30" width="9" height="14" fill="#334155"/>',
    '<rect x="14" y="-18" width="38" height="18" fill="#f1f5f9"/><rect x="40" y="-30" width="9" height="14" fill="#334155"/><rect x="42" y="-26" width="5" height="3" fill="#b91c1c"/><g fill="#334155"><rect x="18" y="-14" width="6" height="5"/><rect x="27" y="-14" width="6" height="5"/><rect x="36" y="-14" width="6" height="5"/></g><rect x="6" y="-8" width="18" height="8" fill="#e08a1e"/><rect x="24" y="-8" width="18" height="8" fill="#2f7fc4"/>')

# ---------- 5. Atlantic ----------
rep('<path d="M0,300 V120 Q40,110 80,150 T200,260 H300 V400Z" fill="#8c6e54"/><path d="M0,125 Q60,120 90,160" stroke="#6a4f3a" stroke-width="6" fill="none"/>',
    '<defs><linearGradient id="cliff" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a4836a"/><stop offset="1" stop-color="#7a5d47"/></linearGradient></defs>'
    '<g><path id="mud" d="M180,262 H640 V400 H180Z" fill="#8a7a64"/><path d="M200,282 q40,-6 80,0 t80,0 t80,0 t80,0 M190,306 q50,-6 100,0 t100,0 t100,0" stroke="#5f523f" stroke-opacity=".45" stroke-width="2" fill="none"/></g>'
    '<path d="M0,300 V120 Q40,110 80,150 T200,260 H300 V400Z" fill="url(#cliff)"/>'
    '<g stroke="#4f3a2b" stroke-opacity=".35" stroke-width="2" fill="none"><path d="M0,176 Q60,170 100,205 T200,266"/><path d="M0,214 Q60,210 110,236 T230,268"/><path d="M0,252 Q70,250 130,262 T260,276"/></g>'
    '<path d="M0,125 Q60,120 90,160" stroke="#4f7a3c" stroke-width="9" fill="none" stroke-linecap="round"/>'
    '<g><rect x="14" y="70" width="14" height="40" fill="#f6efe2"/><rect x="14" y="82" width="14" height="8" fill="#c0392b"/><rect x="14" y="98" width="14" height="6" fill="#c0392b"/><path d="M12,70 h18 l-9,-12z" fill="#7a1f1a"/><rect x="18" y="62" width="6" height="8" fill="#ffd96b"/></g>'
    '<path d="M200,262 q20,-4 40,0 t40,0 H300 v10 H200Z" fill="#4f6f2e" opacity=".85"/>')
rep('<g id="bt"><path d="M0,0 h60 l-10,18 h-40z" fill="#1d4ed8"/><rect x="22" y="-18" width="18" height="18" fill="#f1f5f9"/></g>',
    '<g id="bt"><path d="M0,0 h60 l-10,18 h-40z" fill="#1d4ed8"/><path d="M0,0 h60 l-1,3 h-58z" fill="#e8eef9"/><rect x="22" y="-18" width="18" height="18" fill="#f1f5f9"/><rect x="25" y="-14" width="5" height="5" fill="#334155"/><path d="M44,0 V-34 M44,-34 l14,22 h-14z" stroke="#4b3621" stroke-width="2" fill="#f8e7c8"/><path d="M60,0 q16,10 40,8" stroke="#8a6a38" stroke-width="2" fill="none"/></g>')

# ---------- 6. Arctic ----------
rep('<rect x="-100" y="230" width="800" height="170" fill="#e8f1f8"/>',
    '<g fill="#dfeaf3"><path d="M-100,226 L-40,196 L10,214 L80,176 L150,220 L230,190 L300,222 L380,184 L470,224 L560,196 L640,222 L700,200 V240 H-100Z" opacity=".75"/></g>'
    '<g fill="#fff" opacity=".9"><path d="M-40,196 l-14,16 h20z M80,176 l-16,22 h26z M380,184 l-14,20 h24z M560,196 l-12,16 h20z"/></g>'
    '<defs><linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f9fd"/><stop offset="1" stop-color="#cfe2ef"/></linearGradient></defs>'
    '<rect x="-100" y="230" width="800" height="170" fill="url(#snowg)"/><path d="M-100,238 q90,-12 180,0 t180,0 t180,0 t180,0 V262 H-100Z" fill="#fff" opacity=".7"/>'
    '<g stroke="#9bbad0" stroke-opacity=".5" stroke-width="2" fill="none"><path d="M60,330 l30,-10 l24,12 M300,350 l34,-8 l22,10 M470,320 l26,10 l32,-8"/></g>'
    '<g fill="#7a8794"><rect x="588" y="206" width="9" height="30" rx="2"/><rect x="584" y="226" width="17" height="12" rx="2"/><rect x="576" y="236" width="9" height="30" rx="2"/><rect x="604" y="236" width="9" height="30" rx="2"/><rect x="570" y="258" width="48" height="10" rx="3"/><rect x="580" y="196" width="25" height="12" rx="3"/></g>'
    '<g fill="#5d6a77" opacity=".5"><rect x="589" y="207" width="3" height="29"/><rect x="577" y="237" width="3" height="29"/></g>')
P.write_text(s)
print('art applied')
