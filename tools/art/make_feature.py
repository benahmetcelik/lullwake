# Lullwake feature graphic 1024x500 from the icon + two real en screenshots. Font: Nunito (OFL, assets/fonts). Background: the icon's own background layer from make_icon.py.
from PIL import Image, ImageDraw, ImageFont
F='assets/fonts/'
W,H=1024,500
# Ground = the icon background that make_icon.py rendered (no painting here).
bg=Image.open('tools/art/icon/v1_adaptive_background.png').convert('RGB')
bg=bg.resize((W,W),Image.LANCZOS).crop((0,(W-H)//2,W,(W+H)//2))
d=ImageDraw.Draw(bg)
icon=Image.open('Assets/Art/Icon.png').convert('RGB').resize((150,150),Image.LANCZOS)
m=Image.new('L',(150,150),0); ImageDraw.Draw(m).rounded_rectangle([0,0,149,149],34,fill=255)
bg.paste(icon,(60,95),m)
d.text((60,270),'Lullwake',font=ImageFont.truetype(F+'Nunito-Bold.ttf',72),fill=(0x0F,0x17,0x2A))
d.text((62,360),'Gentle alarm clock with a volume ramp',font=ImageFont.truetype(F+'Nunito-SemiBold.ttf',27),fill=(0x0F,0x17,0x2A))
def shot(name,x,y,w):
    im=Image.open(f'Store/screenshots/en/{name}.png').convert('RGB')
    h=int(w*1920/1080); im=im.resize((w,h),Image.LANCZOS)
    mk=Image.new('L',(w,h),0); ImageDraw.Draw(mk).rounded_rectangle([0,0,w-1,h-1],22,fill=255)
    sh=Image.new('RGBA',(w+20,h+20),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([10,14,w+10,h+14],24,fill=(0,0,0,90))
    bg.paste(sh,(x-10,y-10),sh); bg.paste(im,(x,y),mk)
shot('01_alarms',560,70,230)
shot('05_tap_echo',810,150,230)
bg.save('Store/graphics/feature_1024x500.png')
