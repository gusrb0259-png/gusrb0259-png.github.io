import sys,os
A=sys.argv[:]; sys.argv=['x','/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc']
exec(open('/home/claude/work/b3d/base4.py').read())
r_=math.radians
SP={
 'cat':dict(k='cat',b='#F4A65E',o='#D97B32',cr='#FFF1DC',leg='#F4A65E',paw='#FFF1DC',eye='#2B2430',col='#1D7F9E',ear='#F29C96',nose='#F29C96'),
 'panther':dict(k='cat',b='#3A3644',o='#26232B',cr='#4B4656',leg='#322E3A',paw='#26232B',eye='#F2C230',col='#D9A441',ear='#6A6078',nose='#17151B'),
 'dog':dict(k='dog',b='#35303C',o='#C98A4B',cr='#FBF7F1',leg='#C98A4B',paw='#FBF7F1',eye='#17141B',col='#D9775F',ear='#E9A9A0',nose='#17141B',fur=1),
 'wolf':dict(k='dog',b='#7D8592',o='#B4BAC4',cr='#F2F3F5',leg='#A9AEB6',paw='#F2F3F5',eye='#1D2A3F',col='#4E6E9E',ear='#C9CDD3',nose='#17141B',fur=1),
 'doberman':dict(k='dog',b='#322E36',o='#B5652B',cr='#C27A3E',leg='#B5652B',paw='#B5652B',eye='#120F14',col='#D9A441',ear='#8A4A26',nose='#0F0D11',tall=1),
 'puppy':dict(k='dog',b='#E8C79A',o='#C98A4B',cr='#FFFDF8',leg='#E8C79A',paw='#FFFDF8',eye='#2B2024',col='#1D7F9E',ear='#C98A4B',nose='#3A2A28',flop=1),
 'bunny':dict(k='bun',b='#FAD9E1',o='#F7A9BC',cr='#FFF3F5',leg='#FAD9E1',paw='#FFF3F5',eye='#4A2030',col='#D6204F',ear='#F7A9BC',nose='#E77F98'),
 'boni':dict(k='bun',b='#F6EBE6',o='#FFC2D6',cr='#FFF8F4',leg='#F6EBE6',paw='#FFF8F4',eye='#4A2A20',col='#FFD54A',ear='#FFC2D6',nose='#F08AA6'),
}
def cone_(r1,r2,d,loc,rot,m,par,sq=.55):
    bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=r1,radius2=r2,depth=d,location=loc,rotation=[r_(a) for a in rot]); o=bpy.context.object
    o.scale=(1,sq,1); return fin(m,.05,par)
def head(S,par,happy,loc,turn=38,tilt=0):
    k=S['k']; F=lambda c:mat(c,.55,0,.12); B,O,CR,EAR=F(S['b']),F(S['o']),F(S['cr']),F(S['ear']); K=mat(S['nose'],.15,0,1)
    h=emp((0,tilt,turn),loc); h.parent=par
    sph((.92,.8,.78),(0,0,0),B,h)
    if k=='cat':
        for s in(-1,1):
            cone_(.34,.05,.62,(s*.52,.02,.72),(0,s*20,0),B,h); cone_(.2,.03,.42,(s*.52,-.14,.68),(4,s*20,0),EAR,h,.4)
            for z in(-.02,-.13): tube([(s*.5,-.62,-.2+z),(s*1.02,-.58,-.16+z*2)],.014,F('#FFFFFF' if S['b']!='#3A3644' else '#8A8398'),h)
        sph((.38,.26,.25),(0,-.62,-.2),CR,h); sph((.075,.05,.055),(0,-.88,-.1),K,h)
        for x in(-.21,0,.21): sph((.055,.3,.09),(x,-.38,.62-abs(x)*.3),O,h,(38,0,0))
    if k=='dog':
        for s in(-1,1):
            if S.get('flop'):
                sph((.2,.15,.46),(s*.86,-.02,.12),O,h,(0,s*-20,0))
            else:
                t=S.get('tall'); w,d,x,rz=(.24,.95,.42,10) if t else (.42,.86,.66,28)
                cone_(w,.05,d,(s*x,.02,.86 if t else .74),(0,s*rz,0),B,h); cone_(w*.62,.03,d*.72,(s*x,-.15 if not t else -.1,.8 if t else .7),(3,s*rz,0),EAR,h,.4)
                if S.get('fur'):
                    for j in range(4): cone_(.09,.01,.34,(s*(.86+.06*j),-.02,.62-.2*j),(0,s*(75+12*j),0),B,h,.7)
            sph((.13,.05,.075),(s*.33,-.72,.33),O,h,(0,s*18,0))
        if S.get('fur') or S.get('flop'): sph((.13,.12,.4),(0,-.66,.2),CR,h,(-24,0,0))
        if S.get('fur'):
            for s in(-1,1): sph((.34,.3,.3),(s*.42,-.45,-.32),CR,h)
        sph((.4,.36,.28),(0,-.72,-.24),CR,h); sph((.13,.09,.095),(0,-1.07,-.12),K,h)
        sph((.115,.09,.2),(0,-.93,-.52),F('#F08AA4'),h,(-14,0,0))
    if k=='bun':
        for s,b in((-1,-8),(1,16)):
            sph((.2,.13,.72),(s*.36+(.1 if s>0 else -.05),.05,1.15),B,h,(0,b,0)); sph((.11,.06,.52),(s*.36+(.1 if s>0 else -.05),-.07,1.15),EAR,h,(0,b,0))
        c=mat(S['col']); bpy.ops.mesh.primitive_torus_add(major_radius=.86,minor_radius=.09,major_segments=96,minor_segments=24,location=(0,.02,.36),rotation=(r_(12),0,0)); o=bpy.context.object; o.scale=(.95,.83,1.3); fin(c,0,h)
        for s in(-1,1): sph((.2,.09,.13),(.52+s*.16,-.62,.55),c,h,(0,s*-28,0))
        sph((.075,.07,.08),(.52,-.68,.55),c,h)
        sph((.3,.2,.2),(0,-.66,-.2),CR,h); sph((.075,.05,.055),(0,-.86,-.1),K,h)
        for s in(-1,1): tube([(0,-.86,-.2),(s*.05,-.85,-.26),(s*.12,-.82,-.25)],.016,mat('#4A2A20'),h)
    if k=='cat':
        for s in(-1,1): tube([(0,-.88,-.2),(s*.06,-.87,-.26),(s*.14,-.83,-.24)],.016,mat('#2B2430'),h)
    E=mat(S['eye'],.08,0,1); yb=-.72 if k!='dog' else -.73
    for s in(-1,1):
        x=s*.37
        if happy: tube([(x+.15*math.cos(a),yb-.02+abs(math.cos(a))*.02,.02+.13*math.sin(a)) for a in[math.pi*i/16 for i in range(17)]],.034,mat('#2B2430' if S['b'] not in('#3A3644','#35303C','#322E36') else '#F6E9D2'),h)
        else:
            if S['eye']=='#F2C230': sph((.14,.06,.16),(x,yb+.01,.06),E,h); sph((.05,.04,.12),(x+.01,yb-.045,.06),mat('#120F14',.1),h)
            else:
                if S['b'] in('#35303C','#322E36'): sph((.155,.05,.185),(x,yb+.015,.06),F('#FFFDF8'),h)
                sph((.12,.07,.155),(x,yb,.06),E,h)
            sph((.042,.03,.048),(x-.04,yb-.068,.125),mat('#FFFFFF',.1),h); sph((.02,.02,.022),(x+.045,yb-.064,.0),mat('#FFFFFF',.1),h)
        if k!='dog': sph((.13,.045,.075),(s*.6,-.57,-.14),F('#FF9DB0' if S['b']!='#3A3644' else '#5B5468'),h)
    return h
def leg(S,par,x,y,a,L=.62,front=False):
    p=emp((0,a,0),(x,y,.78)); p.parent=par; F=lambda c:mat(c,.55,0,.12)
    sph((.19,.2,.42),(0,0,-.3),F(S['leg']),p); sph((.22,.23,.15),(.05,0,-.64),F(S['paw']),p)
def tail(S,par,base,w,sit=False):
    F=lambda c:mat(c,.55,0,.12); k=S['k']
    if k=='bun': sph((.24,.24,.24),(base[0]-.05,base[1],base[2]),F(S['cr']),par); return
    if S.get('tall'): sph((.2,.08,.08),(base[0]-.1,base[1],base[2]+.05),F(S['b']),par,(0,30,0)); return
    P_=[(base[0]-.62*math.sin(t*1.15),base[1]+w*t*.5,base[2]+.55*t+ (.1*t*t)) for t in[i/44*1.7 for i in range(45)]]
    if k=='cat': tube(P_,.12,F(S['b']),par); sph((.13,.13,.17),P_[-1],F(S['o'] if S['b']!='#3A3644' else S['b']),par)
    else:
        n=len(P_)
        for i,p in enumerate(P_): r=(.13+.15*math.sin(math.pi*min(1,i/(n-1)*.92+.05))) if S.get('fur') else .13; sph((r,r*.9,r),p,F(S['b'] if i<n*.72 or not S.get('fur') else S['o' if S['b']!='#35303C' else 'b']),par)
def build(name,pose,ph=0,happy=False):
    reset(); s=bpy.context.scene; s.cycles.samples=40; S=SP[name]; k=S['k']; root=emp(); F=lambda c:mat(c,.55,0,.12); C=mat(S['col'])
    if pose=='walk':
        bob=.05*abs(math.sin(ph)) if k!='bun' else 0; g=emp((0,-3*math.cos(ph),0),(0,0,bob)); g.parent=root
        if k=='bun':   # 폴짝 자세: ph 0..1 (웅크림→뻗기→착지)
            st=math.sin(math.pi*ph)
            g.rotation_euler=(0,r_(-16*math.cos(math.pi*ph)*st),0)
            sph((.92+.2*st,.62,.62-.06*st),(-.4,0,.85),F(S['b']),g); sph((.45,.42,.42),(-.95,0,.72),F(S['b']),g)
            for y in(-.38,.38): sph((.42,.17,.15),(-.75-.42*st,y,.18+.16*st),F(S['paw']),g,(0,38*st,0)); sph((.18,.15,.3),(.3+.32*st,y*.7,.34+.12*st),F(S['paw']),g,(0,-58*st,0))
            tail(S,g,(-1.4,0,.95),0); head(S,g,happy,(.42,-.05,1.72+.05*st),34)
        else:
            sph((1.02,.55,.56),(-.35,0,1.0),F(S['b']),g); sph((.55,.4,.3),(-.2,0,.74),F(S['cr'] if S['b']!='#322E36' else S['b']),g); sph((.42,.42,.5),(.42,-.03,1.02),F(S['cr']),g)
            for x,y,q in[(.35,-.27,0),(.35,.27,math.pi),(-.95,-.27,math.pi),(-.95,.27,0)]: leg(S,root,x,y,26*math.sin(ph+q))
            tail(S,g,(-1.25,0,1.15),.5*math.sin(ph)); tor(.46,.1,(.42,-.02,1.32),C,(0,18,0),g); sph((.1,.1,.1),(.68,-.42,1.2),mat(GOLD,.2,.7),g)
            head(S,g,happy,(.68,-.05,1.95),38,2*math.sin(ph))
    else:
        t=-30; g=emp((0,0,26)); g.parent=root
        sph((.76,.66,.86),(0,.12,.78),F(S['b']),g); sph((.46,.32,.55),(0,-.3,.78),F(S['cr']),g)
        for s_ in(-1,1):
            sph((.3,.4,.24),(s_*.52,-.25,.22),F(S['b']),g); sph((.2,.27,.14),(s_*.56,-.62,.12),F(S['paw']),g)
            if k=='bun': sph((.16,.2,.26),(s_*.27,-.55,.78),F(S['paw']),g,(30,0,s_*-18))
            else: sph((.17,.18,.42),(s_*.24,-.5,.45),F(S['leg']),g); sph((.19,.23,.13),(s_*.24,-.62,.12),F(S['paw']),g)
        tail(S,g,(-.55 if k!='bun' else -.6,.5,.3),.2)
        if k!='bun': tor(.5,.1,(0,-.04,1.36),C,(0,0,0),g); sph((.1,.1,.1),(0,-.6,1.26),mat(GOLD,.2,.7),g)
        if name=='boni_db': pass
        head(S,g,happy,(0,-.12,2.0),4)
        if pose=='db':
            d=emp((0,18,0),(0,-.86,.78)); d.parent=g; cyl(.05,1.2,(0,0,0),mat('#DCE6EC',.18,1,0),.01,(0,90,0),d)
            for s_ in(-1,1): cyl(.26,.16,(s_*.62,0,0),mat('#EE86A8'),.05,(0,90,0),d); cyl(.19,.12,(s_*.76,0,0),mat('#D9688E'),.04,(0,90,0),d)
            for s_ in(-1,1): sph((.17,.15,.16),(s_*.3,-.02,.02),F('#FFFFFF'),d)
W_=200
def snap(n,w=W_):
    b=n.startswith('b'); z=1.86 if b else 1.62; _shoot('pet/'+n,w,w,4.7 if b else 4.1,(0,-10,z+.28),(-.12,0,z))
os.makedirs('/home/claude/work/b3d/pet',exist_ok=True)
mode=A[1]
for n in A[2:]:
    if mode=='test': build(n,'sit'); snap(n+'_8'); build(n,'walk',.5 if SP[n]['k']=='bun' else math.pi/2); snap(n+'_2')
    elif mode=='db': build(n,'db'); snap(n+'_db',340)
    else:
        bun=SP[n]['k']=='bun'
        for i in range(8): build(n,'walk',i/7 if bun else i/8*2*math.pi); snap(f'{n}_{i}')
        build(n,'sit'); snap(n+'_8'); build(n,'sit',happy=True); snap(n+'_9')
