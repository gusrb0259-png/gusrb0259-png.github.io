import sys,os,json
A=sys.argv[:]; sys.argv=['x','/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc']
exec(open('/home/claude/work/b3d/base4.py').read())
B=json.load(open('/home/claude/work/b3d/tex/bd.json'))
RIB={'R':'#C41D30','O':'#E0701A','Y':'#C98A12','G':'#178A4A','T':'#0F8F82','B':'#2261CC','I':'#3B2FC9','P':'#5D27BF','K':'#DB2F6C','N':'#22347F','S':'#E8662A','D':'#26262E'}
def curve(pts,m,par,cyc=False,fill=False,ext=0,bev=0,z=0):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='2D' if fill else '3D'; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=5; c.use_fill_caps=True
    if fill:c.fill_mode='BOTH'
    sp=c.splines.new('POLY'); P_=pts[:-1] if cyc else pts; sp.points.add(len(P_)-1); sp.use_cyclic_u=cyc; sp.use_smooth=True
    for q,p in zip(sp.points,P_): q.co=(p[0],p[1],0 if fill else p[2] if len(p)>2 else 0,1)
    o=bpy.data.objects.new('c',c); o.location=(0,0,z); bpy.context.scene.collection.objects.link(o); c.materials.append(m); o.parent=par; return o
def tex(path):
    m=mat('#FFFFFF',.16,.0,1); nt=m.node_tree; p=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path); co=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value=(U/68,U/68,1); mp.inputs['Location'].default_value=(.5,.5,0)
    nt.links.new(co.outputs['Object'],mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'],t.inputs['Vector']); nt.links.new(t.outputs['Color'],p.inputs['Base Color']); return m
U=29  # 1 단위 = 29px
def one(id):
    b=B[id]; R(48); e=emp((79,0,-9)); g=mat(GOLD,.2,.92,.4); T=lambda q:((q[0]-42)/U,(30-q[1])/U)
    O=[T(q) for q in b['out']]; sc=lambda k:[(x*k,y*k) for x,y in O]
    for s in(-1,1):
        box((.46,.95,.07),(s*.36,-1.05,-.16),mat(RIB[b['k']],.55,0,.15),.02,(0,0,s*13),e); box((.13,.95,.075),(s*.36,-1.05,-.158),mat('#FFF3D0',.55,0,.1),.01,(0,0,s*13),e)
    curve(sc(1.0),g,e,True,True,.1,.05)
    o=curve(sc(.9),tex(f'/home/claude/work/b3d/tex/{id}.png'),e,True,True,.02,.02,.16)
    curve([(x*.95,y*.95,.17) for x,y in O],g,e,True,False,0,.06)
    if b['lv']>=3: curve([(x*.8,y*.8,.2) for x,y in O],g,e,True,False,0,.018)
    k=1.56 if b['sh'] in('circle','scallop') else 1.36; dy={'shield':1.8,'pent':-1.2}.get(b['sh'],0)
    ink=mat('#17171C',.2,0,.8) if b['k']=='Y' else mat('#FFF9EA',.25,0,.8)
    for l in b['icon']:
        q=[((x-12)*k/U,((12-y)*k+dy)/U,.27) for x,y in l['p']]; span=max(max(a[0] for a in q)-min(a[0] for a in q),max(a[1] for a in q)-min(a[1] for a in q)); cy=l['c'] and span>.2
        curve([(a,c,.22) for a,c,_ in q],g,e,cy,False,0,.082); curve(q,ink,e,cy,False,0,.05)
        if not cy:
            for z in(q[0],q[-1]): sph((.05,)*3,z,ink,e); sph((.082,)*3,(z[0],z[1],.22),g,e)
    if b['lv']==4:
        for x,y,r in[(-.95,.85,.16),(.98,-.55,.12)]:
            for w in[(r,r*.2,r*.2),(r*.2,r,r*.2)]: sph(w,(x,y,.35),mat('#FFE9A0',.2,.3),e)
    _shoot('badge/'+id,240,280,3.0,(0,-10,3),(0,0,-.24))
os.makedirs('/home/claude/work/b3d/badge',exist_ok=True)
for id in(A[1:] if A[1:]!=['all'] else B):
    one(id)
