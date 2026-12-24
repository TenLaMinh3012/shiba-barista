"""Draw a shiba barista pouring latte art. PIL only."""
import os, math
from PIL import Image, ImageDraw
W, H = 1024, 1024
img = Image.new("RGB", (W, H), (250, 243, 230))
d = ImageDraw.Draw(img)
d.rectangle([0, 760, W, H], fill=(160, 110, 70))              # counter
# shiba body + apron
d.ellipse([330, 430, 700, 820], fill=(222, 150, 70))
d.polygon([(420,560),(610,560),(650,820),(380,820)], fill=(70, 110, 90))
d.ellipse([360, 210, 680, 540], fill=(232, 165, 85))          # head
d.polygon([(390,260),(350,110),(480,200)], fill=(200, 125, 55))
d.polygon([(650,260),(690,110),(560,200)], fill=(200, 125, 55))
d.ellipse([450, 380, 590, 510], fill=(255, 240, 220))         # muzzle
d.ellipse([495, 405, 545, 445], fill=(50, 35, 30))            # nose
d.ellipse([430, 330, 465, 365], fill=(40, 30, 25))
d.ellipse([575, 330, 610, 365], fill=(40, 30, 25))
d.arc([470, 430, 570, 510], 15, 165, fill=(120, 70, 40), width=7)  # smile
# milk pitcher tilted, pouring into cup
d.polygon([(700,470),(830,520),(800,650),(680,600)], fill=(190, 195, 205))
d.line([(705, 590), (640, 720)], fill=(255, 250, 240), width=10)
# cup with heart latte art
d.rounded_rectangle([520, 700, 760, 860], 30, fill=(255, 255, 255))
d.ellipse([545, 705, 735, 775], fill=(150, 95, 55))
for t in range(0, 360, 4):
    a = math.radians(t)
    x = 640 + 34 * (16 * math.sin(a) ** 3) / 16
    y = 738 - 30 * (13*math.cos(a) - 5*math.cos(2*a) - 2*math.cos(3*a) - math.cos(4*a)) / 16
    d.ellipse([x-7, y-7, x+7, y+7], fill=(255, 246, 230))
os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")

# Revised: tightened wording/logic after a second read.
