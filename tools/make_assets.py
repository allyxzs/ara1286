#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL), reflecting the
light-orange delay-diagnosis UI. Run: python3 tools/make_assets.py"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FD = "/usr/share/fonts/truetype/dejavu/"
def font(size, bold=False):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), size)

BG = (23, 16, 10); PANEL = (42, 28, 15); CARD = (54, 36, 18)
INK = (255, 247, 237); MUTED = (216, 180, 143); ORANGE = (251, 146, 60)
LIGHT = (253, 186, 116); PALE = (231, 216, 196); RED = (248, 113, 113)
GREEN = (110, 231, 183)

ROWS = [("C-207", "Insurance Claims Portal", 58, 97, "+67%", RED, "delivery"),
        ("C-201", "Retail Chain Rollout", 53, 79, "+49%", RED, "approval"),
        ("C-204", "Logistics Dashboard", 57, 81, "+42%", ORANGE, "approval"),
        ("C-202", "Bank Onboarding Suite", 68, 92, "+35%", ORANGE, "design")]
RECS = [("Parallelize waiting queues", "C-207 · save ~14.4 days"),
        ("Daily unblocking ritual", "C-207 · save ~11.2 days"),
        ("Parallelize waiting queues", "C-201 · save ~9.2 days"),
        ("Parallelize waiting queues", "C-204 · save ~9.2 days")]

def frame(progress=1.0):
    img = Image.new("RGB", (1280, 720), BG)
    d = ImageDraw.Draw(img)
    d.ellipse([900, -280, 1440, 230], fill=(74, 42, 14))
    d.text((48, 34), "ARA 1286 · DELAY DIAGNOSIS", font=font(15, True), fill=LIGHT)
    d.text((48, 60), "Commercial Project Consultant", font=font(42, True), fill=INK)
    for i, b in enumerate(("EN", "PT", "ES")):
        x = 1080 + i * 58
        d.rounded_rectangle([x, 44, x + 50, 80], 18,
                            fill=(255, 237, 213) if b == "EN" else PANEL)
        d.text((x + 13, 53), b, font=font(15, True),
               fill=(67, 20, 7) if b == "EN" else MUTED)
    kpis = [("AVERAGE DELAY", "+33.5%", ORANGE), ("DAYS LOST WAITING", "128 days", INK),
            ("POTENTIAL SAVING", "~181 days", INK), ("AVG EFFICIENCY", "59.2/100", INK)]
    for i, (label, value, color) in enumerate(kpis):
        x = 48 + i * 302
        d.rounded_rectangle([x, 128, x + 282, 224], 20, fill=PANEL, outline=(96, 62, 30), width=2)
        d.text((x + 20, 146), label, font=font(13, True), fill=MUTED)
        d.text((x + 20, 172), value, font=font(34, True), fill=color)
    for j, (pid, name, planned, actual, delay, color, bottleneck) in enumerate(ROWS):
        y = 252 + j * 108
        d.rounded_rectangle([48, y, 800, y + 94], 18, fill=CARD)
        d.rectangle([48, y, 53, y + 94], fill=color)
        d.text((72, y + 12), f"{pid}  {name}", font=font(17, True), fill=INK)
        d.text((690, y + 12), delay, font=font(20, True), fill=color)
        for k, (val, fill, label) in enumerate(((planned, PALE, "Planned"),
                                                (actual, ORANGE, "Actual"))):
            by = y + 44 + k * 22
            d.text((72, by), label, font=font(12), fill=MUTED)
            d.rounded_rectangle([150, by + 2, 560, by + 13], 5, fill=(74, 48, 24))
            w = int(410 * val / 100 * progress)
            if w > 4:
                d.rounded_rectangle([150, by + 2, 150 + w, by + 13], 5, fill=fill)
            d.text((575, by), f"{val} days", font=font(12), fill=MUTED)
        d.text((690, y + 52), bottleneck, font=font(13, True), fill=LIGHT)
    d.rounded_rectangle([828, 252, 1232, 676], 20, fill=PANEL, outline=(96, 62, 30), width=2)
    d.text((856, 274), "Ranked recommendations", font=font(19, True), fill=INK)
    for i, (title, sub) in enumerate(RECS):
        y = 330 + i * 84
        d.ellipse([856, y, 892, y + 36], fill=ORANGE)
        d.text((867, y + 7), str(i + 1), font=font(16, True), fill=(67, 20, 7))
        d.text((908, y + 2), title, font=font(15, True), fill=INK)
        d.text((908, y + 26), sub, font=font(13), fill=MUTED)
    return img

def main():
    frame(1.0).save(os.path.join(ROOT, "assets/print.png"))
    frames = [frame((i + 1) / 14) for i in range(14)] + [frame(1.0)] * 6
    frames[0].save(os.path.join(ROOT, "assets/demo.gif"), save_all=True,
                   append_images=frames[1:], duration=110, loop=0)
    print("wrote assets/print.png and assets/demo.gif")

if __name__ == "__main__":
    main()
