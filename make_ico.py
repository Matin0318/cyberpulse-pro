from PIL import Image, ImageDraw, ImageFont
import os

def create_ico():
    img = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse([10, 10, 246, 246], outline="#00ff66", width=16)
    draw.ellipse([30, 30, 226, 226], fill="#0a0a12", outline="#00ffcc", width=8)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 110)
    except:
        font = ImageFont.load_default()
    draw.text((80, 60), "CP", fill="#00ff66", font=font)
    os.makedirs("assets", exist_ok=True)
    img.save("assets/icon.ico", format="ICO", sizes=[(256, 256), (64, 64), (32, 32), (16, 16)])

if __name__ == "__main__":
    create_ico()
