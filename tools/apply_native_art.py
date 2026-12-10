"""Copies the icon and launch artwork into the Android and iOS projects (needs Pillow)."""
from PIL import Image
import pathlib
R=pathlib.Path(__file__).resolve().parent.parent; A=R/'outputs/assets'; I=A/'icons'
res=R/'android/app/src/main/res'
fg=Image.open(I/'android-foreground.png').convert('RGBA'); bg=Image.open(I/'android-background.png').convert('RGB'); full=Image.open(I/'icon-1024.png').convert('RGB')
for d,k in dict(mdpi=1,hdpi=1.5,xhdpi=2,xxhdpi=3,xxxhdpi=4).items():
    m=res/f'mipmap-{d}'; a=int(108*k); s=int(48*k)
    fg.resize((a,a),Image.LANCZOS).save(m/'ic_launcher_foreground.png'); bg.resize((a,a),Image.LANCZOS).save(m/'ic_launcher_background.png')
    for n in('ic_launcher','ic_launcher_round'): full.resize((s,s),Image.LANCZOS).save(m/f'{n}.png')
for n in('ic_launcher','ic_launcher_round'):
    f=res/f'mipmap-anydpi-v26/{n}.xml'; f.write_text(f.read_text().replace('@color/ic_launcher_background','@mipmap/ic_launcher_background'))
hero=Image.open(A/'creatures/002_fernwhirl.png').convert('RGBA')
def splash(p):
    w,h=Image.open(p).size; im=Image.new('RGB',(w,h),'#142522'); s=max(1,min(w,h)//4//32); t=hero.resize((32*s,32*s),Image.NEAREST); im.paste(t,((w-32*s)//2,(h-32*s)//2),t); im.save(p,optimize=True)
for p in list(res.glob('drawable*/splash.png'))+list((R/'ios/App/App/Assets.xcassets/Splash.imageset').glob('*.png')): splash(p)
full.save(R/'ios/App/App/Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png')
