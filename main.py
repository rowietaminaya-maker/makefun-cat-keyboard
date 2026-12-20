#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

A program that writes ONE picture (cat.png): a cat caught sitting on a
keyboard, one paw still planted on ENTER, wearing an innocent denying
expression, while the monitor glows with the gibberish it just sent.
Close-up comedy that reads at thumbnail size. Pillow only.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 900


def font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def draw():
    img = Image.new("RGB", (W, H), (24, 22, 38))
    d = ImageDraw.Draw(img, "RGBA")

    # monitor with gibberish
    d.rounded_rectangle([640, 60, 1160, 520], 24, fill=(16, 20, 34), outline=(90, 100, 140), width=6)
    d.rounded_rectangle([665, 85, 1135, 470], 14, fill=(30, 42, 66))
    d.text((690, 105), "To: EVERYONE", font=font(34), fill=(160, 200, 255))
    gibberish = ["asdfghjkl;;;;", "qwertyuiop[]\\", "zzzzzz!!!!!!", "lkjhgfdsa1234",
                 "mmmmmm,,,,,,", "poiuytrewq;;"]
    for i, line in enumerate(gibberish):
        d.text((690, 165 + i * 46), line, font=font(38), fill=(120, 255, 170))
    d.rounded_rectangle([760, 445, 970, 495], 10, fill=(220, 60, 70))
    d.text((782, 452), "SENT ✓", font=font(34), fill=(255, 255, 255))
    d.rectangle([870, 520, 930, 580], fill=(60, 64, 84))
    d.rounded_rectangle([790, 575, 1010, 600], 8, fill=(60, 64, 84))

    # desk
    d.rectangle([0, 640, W, H], fill=(74, 52, 40))
    d.rectangle([0, 640, W, 660], fill=(96, 68, 50))

    # keyboard (perspective-ish rows)
    d.rounded_rectangle([90, 660, 1110, 870], 26, fill=(38, 40, 56), outline=(110, 116, 150), width=5)
    rows = ["1234567890", "QWERTYUIOP", "ASDFGHJKL;", "ZXCVBNM,./"]
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            x = 130 + c * 92 + r * 22
            y = 682 + r * 46
            d.rounded_rectangle([x, y, x + 78, y + 38], 8, fill=(62, 66, 92))
            d.text((x + 26, y + 6), ch, font=font(24), fill=(210, 216, 240))
    # ENTER key under the paw, glowing
    d.rounded_rectangle([880, 774, 1080, 820], 10, fill=(255, 170, 40), outline=(255, 230, 160), width=4)
    d.text((915, 782), "ENTER", font=font(30), fill=(60, 30, 0))
    # a few keycaps flying off
    for (x, y, ch, ang) in [(655, 585, "A", 0), (745, 545, "S", 0), (835, 590, "D", 0)]:
        d.rounded_rectangle([x, y, x + 56, y + 48], 9, fill=(80, 86, 118), outline=(200, 208, 235), width=3)
        d.text((x + 17, y + 10), ch, font=font(28), fill=(255, 255, 255))

    # cat body sitting on the keyboard
    fur, fur_dark, cream = (238, 154, 74), (205, 118, 48), (255, 238, 214)
    d.ellipse([180, 430, 640, 780], fill=fur)                      # body
    d.ellipse([300, 560, 540, 770], fill=cream)                    # belly
    for x in (250, 330, 470, 550):                                 # stripes
        d.arc([x, 450, x + 70, 620], 200, 340, fill=fur_dark, width=14)
    # tail curling up on the left, guilty tip flicking
    d.line([(215, 715), (95, 665), (70, 560), (95, 480)], fill=fur, width=50, joint="curve")
    d.ellipse([63, 448, 127, 512], fill=fur_dark)
    # hind paws on keys
    d.ellipse([205, 730, 330, 800], fill=cream, outline=fur_dark, width=4)
    d.ellipse([470, 740, 595, 810], fill=cream, outline=fur_dark, width=4)
    # front leg stretched to ENTER — paw still planted
    d.line([(540, 600), (760, 720), (945, 785)], fill=fur, width=64, joint="curve")
    d.ellipse([900, 748, 1010, 822], fill=cream, outline=fur_dark, width=5)
    for dx in (925, 955, 985):
        d.line([(dx, 758), (dx, 782)], fill=fur_dark, width=5)
    # other front paw raised in denial
    d.line([(300, 580), (185, 470)], fill=fur, width=58)
    d.ellipse([128, 408, 232, 492], fill=cream, outline=fur_dark, width=5)
    for dx in (152, 180, 208):
        d.line([(dx, 420), (dx, 446)], fill=fur_dark, width=5)

    # head: big, close-up, innocent denying face
    d.polygon([(255, 300), (300, 150), (385, 255)], fill=fur)      # ears
    d.polygon([(480, 255), (565, 150), (610, 300)], fill=fur)
    d.polygon([(285, 275), (308, 195), (355, 250)], fill=(255, 170, 180))
    d.polygon([(510, 250), (557, 195), (580, 275)], fill=(255, 170, 180))
    d.ellipse([235, 220, 630, 560], fill=fur)
    d.ellipse([320, 400, 545, 555], fill=cream)                    # muzzle
    for x in (350, 415, 480):                                      # forehead stripes
        d.line([(x, 245), (x, 300)], fill=fur_dark, width=13)
    # wide innocent eyes looking away
    for cx in (345, 520):
        d.ellipse([cx - 52, 330, cx + 52, 430], fill=(255, 255, 255))
        d.ellipse([cx - 8, 352, cx + 44, 418], fill=(30, 26, 24))  # pupils glancing right
        d.ellipse([cx + 22, 360, cx + 40, 380], fill=(255, 255, 255))
    # raised brows = "who, me?"
    d.arc([285, 290, 405, 360], 200, 330, fill=fur_dark, width=11)
    d.arc([460, 290, 580, 360], 210, 340, fill=fur_dark, width=11)
    # nose + small denying mouth
    d.polygon([(415, 445), (450, 445), (432, 468)], fill=(235, 110, 130))
    d.arc([395, 455, 435, 495], 20, 160, fill=(120, 60, 40), width=6)
    d.arc([430, 455, 470, 495], 20, 160, fill=(120, 60, 40), width=6)
    # blush + whiskers
    d.ellipse([268, 440, 338, 482], fill=(255, 150, 150, 130))
    d.ellipse([527, 440, 597, 482], fill=(255, 150, 150, 130))
    for (x1, y1, x2, y2) in [(300, 465, 185, 445), (300, 485, 190, 500),
                             (565, 465, 680, 445), (565, 485, 675, 500)]:
        d.line([(x1, y1), (x2, y2)], fill=(255, 245, 230), width=5)

    # speech bubble: the denial
    d.rounded_rectangle([60, 60, 470, 185], 34, fill=(255, 255, 255))
    d.polygon([(300, 180), (360, 180), (315, 245)], fill=(255, 255, 255))
    d.text((92, 82), "Wasn't me.", font=font(52), fill=(30, 28, 40))
    d.text((92, 138), "(paw still on ENTER)", font=font(27), fill=(120, 118, 135))

    return img


if __name__ == "__main__":
    draw().save("cat.png")
    print("wrote cat.png", W, "x", H)
