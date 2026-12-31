from PIL import Image
import os,json
D='/home/claude/site/assets/d3'
def sv(src,dst,w=None,q=88):
    im=Image.open(src).convert('RGBA')
    if w and w!=im.width: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    os.makedirs(os.path.dirname(dst),exist_ok=True); im.save(dst,quality=q,method=6)
for P in 'WNPC':
    d=f'{D}/{P}'
    for n,w in [('stamp',260),('stamp_on',260),('flame',160),('journey',1040),('pin',100),('t_home',112),('t_ex',112),('t_food',112),('t_log',112),('t_me',112)]: sv(f'{P}/{n}.png',f'{d}/{n}.webp',w)
    sv('W/moon.png',f'{d}/moon.webp',300)
    for i in range(21): sv(f'{P}/ring/{i:02d}.png',f'{d}/ring/{i:02d}.webp')
    fr=[Image.open(f'{P}/fr/d{i:02d}.png').convert('RGBA').resize((320,269),Image.LANCZOS) for i in range(24)]
    fr[0].save(f'{d}/dumbbell.webp',save_all=True,append_images=fr[1:],duration=110,loop=0,quality=82,method=4); fr[0].save(f'{d}/dumbbell_still.webp',quality=88)
for k in json.load(open('tex/bd.json')): sv(f'badge/{k}.png',f'{D}/badge/{k}.webp',200)
for n in 'cat panther dog wolf doberman puppy bunny boni'.split():
    S=Image.new('RGBA',(2000,200))
    for i in range(10): S.paste(Image.open(f'pet/{n}_{i}.png').convert('RGBA'),(i*200,0))
    os.makedirs(D+'/pet',exist_ok=True); S.save(f'{D}/pet/{n}.webp',quality=86,method=6)
sv('pet/boni_db.png',f'{D}/boni.webp',300)
