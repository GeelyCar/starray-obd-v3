# Generates launcher icons into the Capacitor Android project (run in CI after `cap add android`).
import os, math, glob
from PIL import Image, ImageDraw
def glyph(size, bg):
    S=size*4; im=Image.new('RGBA',(S,S),bg); d=ImageDraw.Draw(im); c=S/2
    def arc(r,w,a0,a1,col):
        d.arc([c-r,c-r,c+r,c+r],a0,a1,fill=col,width=int(w))
    r=S*.27; w=S*.055
    arc(r,w,135,405,(255,255,255,40))
    for i in range(60):
        t=i/59; col=(int(34+(139-34)*t),int(211+(92-211)*t),int(238+(246-238)*t),255)
        arc(r,w,135+t*190,135+t*190+6,col)
    a=math.radians(135+.62*270); L=r*.78
    d.line([c,c,c+L*math.cos(a),c+L*math.sin(a)],fill=(255,255,255,255),width=int(S*.03))
    d.ellipse([c-S*.04,c-S*.04,c+S*.04,c+S*.04],fill=(34,211,238,255))
    return im.resize((size,size),Image.LANCZOS)
dens={'mdpi':48,'hdpi':72,'xhdpi':96,'xxhdpi':144,'xxxhdpi':192}
res='android/app/src/main/res'
for k,px in dens.items():
    dd=f'{res}/mipmap-{k}'
    if not os.path.isdir(dd): continue
    full=glyph(px,(8,11,22,255)); full.save(f'{dd}/ic_launcher.png'); full.save(f'{dd}/ic_launcher_round.png')
    fg=px*108//48; g=glyph(fg,(0,0,0,0)); g.save(f'{dd}/ic_launcher_foreground.png')
for f in glob.glob(f'{res}/values/ic_launcher_background.xml'):
    open(f,'w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources><color name="ic_launcher_background">#080B16</color></resources>\n')
print('icons done')
