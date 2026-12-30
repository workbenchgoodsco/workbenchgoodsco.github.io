# Inline SVG figures for guides. Palette matches site CSS.
INK="#18212b"; BRASS="#a87b32"; MUTED="#6b6f72"; RULE="#e2dccf"; CARD="#fffdf9"; SOFT="#efe4cf"
F="font-family:Inter,system-ui,sans-serif"
S="font-family:Fraunces,Georgia,serif"

def wrap(svg, cap):
    return f"<figure class='fig'>{svg}<figcaption>{cap}</figcaption></figure>"

def metar():
    parts=[("KHWD","Station"),("221853Z","Day / time"),("30008KT","Wind"),("10SM","Visibility"),("FEW030","Sky"),("18/09","Temp / dew"),("A3001","Altimeter")]
    widths=[len(p[0])*17+26 for p in parts]
    gap=10; total=sum(widths)+gap*(len(parts)-1); x=(760-total)/2
    out=[]
    for (code,lab),w in zip(parts,widths):
        out.append(f"<rect x='{x:.0f}' y='40' width='{w}' height='52' rx='6' fill='{INK}'/>"
                   f"<text x='{x+w/2:.0f}' y='74' text-anchor='middle' style='font:600 22px ui-monospace,Menlo,monospace' fill='#f1dcae'>{code}</text>"
                   f"<line x1='{x+w/2:.0f}' y1='92' x2='{x+w/2:.0f}' y2='112' stroke='{BRASS}' stroke-width='1.5'/>"
                   f"<text x='{x+w/2:.0f}' y='132' text-anchor='middle' style='{F};font-weight:600;font-size:12px;letter-spacing:.08em' fill='{BRASS}'>{lab.upper()}</text>")
        x+=w+gap
    svg=f"<svg viewBox='0 0 760 160' role='img' aria-label='A METAR split into its parts: station, day and time, wind, visibility, sky condition, temperature and dew point, altimeter'><rect width='760' height='160' rx='12' fill='{CARD}' stroke='{RULE}'/><text x='24' y='26' style='{F};font-size:11px;font-weight:600;letter-spacing:.16em' fill='{MUTED}'>METAR</text>{''.join(out)}</svg>"
    return wrap(svg,"Every METAR follows the same order. Read it left to right.")

def wire():
    rows=[("14 AWG",15,4),("12 AWG",20,5),("10 AWG",30,6.5),("8 AWG",40,8.5),("6 AWG",55,11)]
    out=[];y=50
    for g,a,r in rows:
        bar=a/55*360
        out.append(f"<circle cx='70' cy='{y}' r='{r*1.6+4}' fill='#d9e0e4' stroke='#9aa4ab'/><circle cx='70' cy='{y}' r='{r*1.6}' fill='#c87533'/>"
                   f"<text x='110' y='{y+5}' style='{S};font-size:19px' fill='{INK}'>{g}</text>"
                   f"<rect x='220' y='{y-12}' width='{bar:.0f}' height='24' rx='4' fill='{INK}'/>"
                   f"<text x='{230+bar:.0f}' y='{y+5}' style='{F};font-weight:600;font-size:15px' fill='{BRASS}'>{a} A</text>")
        y+=52
    svg=f"<svg viewBox='0 0 680 300' role='img' aria-label='Copper wire cross-sections from 14 AWG to 6 AWG with typical amp ratings: 15, 20, 30, 40 and 55 amps'><rect width='680' height='300' rx='12' fill='{CARD}' stroke='{RULE}'/>{''.join(out)}</svg>"
    return wrap(svg,"Smaller gauge number, thicker wire, more amps. Typical copper NM-B ratings.")

def leak():
    sw=[("#3a2414","Brown / black","Engine oil"),("#c8233a","Red / pink","Transmission or power steering"),("#3fb34f","Green / orange","Coolant"),
        ("#d9b45a","Clear to amber","Brake fluid"),("#3a8de0","Blue","Washer fluid"),("#dfe8ea","Clear, like water","A/C condensation")]
    out=[]
    for i,(c,n,m) in enumerate(sw):
        cx=30+(i%3)*240; cy=30+(i//3)*120
        out.append(f"<path d='M{cx+30} {cy+12} C {cx+18} {cy+34}, {cx+12} {cy+46}, {cx+12} {cy+56} a18 18 0 0 0 36 0 C {cx+48} {cy+46}, {cx+42} {cy+34}, {cx+30} {cy+12}Z' fill='{c}' stroke='#0002'/>"
                   f"<text x='{cx+62}' y='{cy+44}' style='{S};font-size:18px' fill='{INK}'>{n}</text>"
                   f"<text x='{cx+62}' y='{cy+66}' style='{F};font-size:13px' fill='{MUTED}'>{m}</text>")
    svg=f"<svg viewBox='0 0 740 270' role='img' aria-label='Car fluid colors: brown or black engine oil, red transmission fluid, green or orange coolant, amber brake fluid, blue washer fluid, clear A/C water'><rect width='740' height='270' rx='12' fill='{CARD}' stroke='{RULE}'/>{''.join(out)}</svg>"
    return wrap(svg,"Match the drip color on a piece of white cardboard to the fluid.")

def janka():
    rows=[("Eastern white pine",380,"#e8d3a6"),("Black cherry",950,"#a0522d"),("Black walnut",1010,"#5a3d2b"),("Red oak",1290,"#c48a5a"),("White oak",1360,"#b89466"),("Hard maple",1450,"#ecd9b0"),("Hickory",1820,"#c9a273")]
    out=[];y=46
    for n,v,c in rows:
        w=v/1820*420
        out.append(f"<text x='24' y='{y+5}' style='{F};font-size:14px' fill='{INK}'>{n}</text>"
                   f"<rect x='190' y='{y-11}' width='{w:.0f}' height='22' rx='3' fill='{c}' stroke='#0002'/>"
                   f"<text x='{198+w:.0f}' y='{y+5}' style='{F};font-weight:600;font-size:13px' fill='{BRASS}'>{v:,}</text>")
        y+=36
    svg=f"<svg viewBox='0 0 700 300' role='img' aria-label='Bar chart of Janka hardness: white pine 380, cherry 950, walnut 1010, red oak 1290, white oak 1360, hard maple 1450, hickory 1820 lbf'><rect width='700' height='300' rx='12' fill='{CARD}' stroke='{RULE}'/><text x='24' y='22' style='{F};font-size:11px;font-weight:600;letter-spacing:.16em' fill='{MUTED}'>JANKA HARDNESS (LBF)</text>{''.join(out)}</svg>"
    return wrap(svg,"Higher numbers resist dents better. Bar colors approximate each wood's tone.")

def squawk():
    codes=[("1200","VFR"),("7500","Hijack"),("7600","Lost comms"),("7700","Emergency")]
    out=[]
    for i,(c,l) in enumerate(codes):
        x=24+i*178
        out.append(f"<rect x='{x}' y='36' width='160' height='92' rx='10' fill='{INK}'/>"
                   f"<rect x='{x+14}' y='50' width='132' height='48' rx='4' fill='#0d1218' stroke='#2c3947'/>"
                   f"<text x='{x+80}' y='85' text-anchor='middle' style='font:600 30px ui-monospace,Menlo,monospace;letter-spacing:4px' fill='#7fe3a0'>{c}</text>"
                   f"<text x='{x+80}' y='118' text-anchor='middle' style='{F};font-size:10px;font-weight:600;letter-spacing:.2em' fill='#8b98a5'>ALT</text>"
                   f"<text x='{x+80}' y='158' text-anchor='middle' style='{S};font-size:18px' fill='{INK}'>{l}</text>")
    svg=f"<svg viewBox='0 0 740 180' role='img' aria-label='Transponder codes: 1200 VFR, 7500 hijack, 7600 lost communications, 7700 emergency'><rect width='740' height='180' rx='12' fill='{CARD}' stroke='{RULE}'/>{''.join(out)}</svg>"
    return wrap(svg,"The four codes to know cold before your first solo.")

def vfr():
    cloud=f"<g fill='#fff' stroke='#c9c2b4' stroke-width='1.5'><ellipse cx='370' cy='150' rx='110' ry='38'/><ellipse cx='320' cy='130' rx='55' ry='40'/><ellipse cx='400' cy='118' rx='65' ry='48'/><ellipse cx='450' cy='145' rx='50' ry='32'/></g><rect x='262' y='140' width='216' height='45' fill='#fff'/>"
    arr=lambda x1,y1,x2,y2: f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{BRASS}' stroke-width='2' marker-start='url(#a)' marker-end='url(#a)'/>"
    lab=lambda x,y,t,a='middle': f"<text x='{x}' y='{y}' text-anchor='{a}' style='{F};font-weight:600;font-size:14px' fill='{INK}'>{t}</text>"
    plane="<path d='M0 0 l18 -3 l8 -10 l4 0 l-4 10 l14 -1 l4 -5 l3 0 l-2 6 l2 6 l-3 0 l-4 -5 l-14 -1 l4 10 l-4 0 l-8 -10 z' fill='%s'/>"%INK
    svg=(f"<svg viewBox='0 0 740 330' role='img' aria-label='Cloud clearance diagram for Class C, D and E below 10,000 feet: 1,000 feet above, 500 feet below, 2,000 feet horizontal, 3 statute miles visibility'>"
         f"<defs><marker id='a' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0 0 L10 5 L0 10z' fill='{BRASS}'/></marker></defs>"
         f"<rect width='740' height='330' rx='12' fill='#eef2f4' stroke='{RULE}'/>{cloud}"
         f"<rect x='255' y='70' width='230' height='150' fill='none' stroke='{INK}' stroke-dasharray='5 5' opacity='.35'/>"
         f"{arr(370,82,370,22)}{lab(380,52,'1,000 ft above','start')}"
         f"{arr(370,190,370,268)}{lab(380,234,'500 ft below','start')}"
         f"{arr(490,150,690,150)}{lab(590,140,'2,000 ft horizontal')}"
         ""
         f"<text x='24' y='310' style='{S};font-size:20px' fill='{INK}'>3 SM visibility</text>"
         f"<text x='716' y='310' text-anchor='end' style='{F};font-size:12px;letter-spacing:.12em;font-weight:600' fill='{MUTED}'>CLASS C, D, E BELOW 10,000 FT MSL</text></svg>")
    return wrap(svg,"The 3-152 rule: 3 miles, 1,000 above, 500 below, 2,000 horizontal.")

def router():
    W="#d9b98a"; E="#b8935f"
    prof={
     "Roundover":"M0 0 H70 A30 30 0 0 1 100 30 V100 H0Z",
     "Chamfer":"M0 0 H70 L100 30 V100 H0Z",
     "Cove":"M0 0 H70 V0 A30 30 0 0 0 100 30 V100 H0Z",
     "Ogee":"M0 0 H60 C 75 0, 72 22, 85 22 C 98 22, 100 32, 100 45 V100 H0Z",
     "Rabbet":"M0 0 H70 V30 H100 V100 H0Z",
    }
    out=[]
    for i,(n,d) in enumerate(prof.items()):
        x=34+i*140
        out.append(f"<g transform='translate({x},40)'><path d='{d}' fill='{W}' stroke='{E}' stroke-width='1.5'/>"
                   f"<path d='M10 60 q20 -6 40 0 t40 0' fill='none' stroke='{E}' opacity='.5'/><path d='M10 80 q20 -6 40 0 t40 0' fill='none' stroke='{E}' opacity='.5'/></g>"
                   f"<text x='{x+50}' y='172' text-anchor='middle' style='{S};font-size:18px' fill='{INK}'>{n}</text>")
    svg=f"<svg viewBox='0 0 740 200' role='img' aria-label='Edge profiles cut by router bits: roundover, chamfer, cove, ogee and rabbet'><rect width='740' height='200' rx='12' fill='{CARD}' stroke='{RULE}'/><text x='24' y='24' style='{F};font-size:11px;font-weight:600;letter-spacing:.16em' fill='{MUTED}'>EDGE PROFILES, END VIEW</text>{''.join(out)}</svg>"
    return wrap(svg,"What each bit leaves on the edge of a board, seen from the end.")

def fini():
    steps=[("Pick the trip","Often a favorite route"),("Family on board","Seats for loved ones"),("Final landing","Applause in the cabin"),("Water salute","Two fire trucks, one arch"),("Gate party","Signs, cake, photos")]
    out=[]
    for i,(h,s) in enumerate(steps):
        x=40+i*140
        out.append(f"<circle cx='{x+30}' cy='70' r='16' fill='{INK if i!=3 else BRASS}'/><text x='{x+30}' y='76' text-anchor='middle' style='{F};font-weight:600;font-size:14px' fill='#fff'>{i+1}</text>"
                   f"<text x='{x+30}' y='118' text-anchor='middle' style='{S};font-size:17px' fill='{INK}'>{h}</text>"
                   f"<text x='{x+30}' y='140' text-anchor='middle' style='{F};font-size:12px' fill='{MUTED}'>{s}</text>")
    line=f"<line x1='70' y1='70' x2='630' y2='70' stroke='{RULE}' stroke-width='3'/>"
    arch=f"<path d='M 532 52 Q 570 6 608 52' fill='none' stroke='#7fb3d5' stroke-width='3' stroke-dasharray='2 5' stroke-linecap='round'/>"
    svg=f"<svg viewBox='0 0 740 170' role='img' aria-label='A fini flight in five steps: pick the trip, family on board, final landing, water salute, gate party'><rect width='740' height='170' rx='12' fill='{CARD}' stroke='{RULE}'/><text x='24' y='26' style='{F};font-size:11px;font-weight:600;letter-spacing:.16em' fill='{MUTED}'>A TYPICAL FINI FLIGHT</text>{line}{arch}{''.join(out)}</svg>"
    return wrap(svg,"Every airline and airport does it a little differently, but most fini flights follow this arc.")

FIGS={"how-to-read-a-metar":metar,"wire-gauge-amp-chart":wire,"car-fluid-leak-color-guide":leak,"wood-hardness-chart-janka":janka,
      "transponder-squawk-codes":squawk,"vfr-weather-minimums":vfr,"router-bit-profiles-guide":router,"pilot-fini-flight-tradition":fini}
