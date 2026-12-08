"""Drawing helpers for the OrbitFrame example scene."""
from math import sin, cos, pi
from PIL import Image, ImageDraw, ImageFont


def load_font(size: int):
    """Load a common system font, falling back to Pillow's default."""
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/Library/Fonts/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size=size)
        except OSError:
            pass
    return ImageFont.load_default()


def draw_background(draw, width, height):
    draw.rectangle((0, 0, width, height), fill=(7, 12, 31))
    # Sparse stars add depth without distracting from the explanation.
    for i in range(90):
        x = (i * 197 + 43) % width
        y = (i * 113 + 29) % height
        r = 1 if i % 5 else 2
        shade = 90 + (i * 17) % 100
        draw.ellipse((x-r, y-r, x+r, y+r), fill=(shade, shade, min(255, shade+25)))


def draw_scene(frame, width, height, total_frames):
    """Draw one frame of the illustrative solar-wind scene."""
    image = Image.new("RGB", (width, height), (7, 12, 31))
    draw = ImageDraw.Draw(image)
    draw_background(draw, width, height)

    # Header
    title_font = load_font(max(22, width // 38))
    small_font = load_font(max(13, width // 85))
    draw.text((int(width*.055), int(height*.055)), "WHEN THE SUN MEETS EARTH",
              font=title_font, fill=(239, 244, 255))
    draw.text((int(width*.058), int(height*.12)),
              "A simplified view of the solar wind and our magnetic shield",
              font=small_font, fill=(155, 177, 211))

    # Sun on the left
    sun_x, sun_y = int(width*.15), int(height*.53)
    sun_r = int(height*.105)
    for k in range(4, 0, -1):
        rr = int(sun_r * (1 + k*.22))
        draw.ellipse((sun_x-rr, sun_y-rr, sun_x+rr, sun_y+rr),
                     fill=(45 + k*8, 28 + k*3, 18))
    draw.ellipse((sun_x-sun_r, sun_y-sun_r, sun_x+sun_r, sun_y+sun_r),
                 fill=(255, 166, 65))
    draw.ellipse((sun_x-int(sun_r*.68), sun_y-int(sun_r*.68),
                  sun_x+int(sun_r*.68), sun_y+int(sun_r*.68)),
                 fill=(255, 210, 105))

    # Earth on the right
    earth_x, earth_y = int(width*.76), int(height*.53)
    earth_r = int(height*.075)

    # Magnetic field curves, gently pulsing in time.
    pulse = 1.0 + 0.025 * sin(2*pi*frame/max(1, total_frames))
    for idx in range(5):
        spread = (1.25 + idx*.34) * pulse
        points_top, points_bottom = [], []
        for j in range(61):
            u = j / 60
            x = earth_x - int(width*(.27 - .045*u))
            yoff = int(height*.12*spread*sin(pi*u))
            points_top.append((x, earth_y - yoff))
            points_bottom.append((x, earth_y + yoff))
        draw.line(points_top, fill=(48, 123, 205), width=2)
        draw.line(points_bottom, fill=(48, 123, 205), width=2)

    # Earth glow and disk
    glow = int(earth_r*1.5)
    draw.ellipse((earth_x-glow, earth_y-glow, earth_x+glow, earth_y+glow),
                 fill=(12, 38, 80))
    draw.ellipse((earth_x-earth_r, earth_y-earth_r,
                  earth_x+earth_r, earth_y+earth_r), fill=(35, 112, 190))
    # Simple land shapes
    draw.ellipse((earth_x-int(earth_r*.45), earth_y-int(earth_r*.55),
                  earth_x+int(earth_r*.18), earth_y+int(earth_r*.12)),
                 fill=(80, 174, 123))
    draw.ellipse((earth_x+int(earth_r*.12), earth_y+int(earth_r*.08),
                  earth_x+int(earth_r*.55), earth_y+int(earth_r*.55)),
                 fill=(80, 174, 123))

    # Solar-wind particles travel toward the magnetic field.
    for p in range(28):
        phase = (frame / max(1, total_frames) + p / 28) % 1.0
        x = int(width*.27 + phase*width*.36)
        y = int(height*.53 + sin(p*2.13 + frame*.035)*height*.13)
        radius = 2 + (p % 3)
        draw.ellipse((x-radius, y-radius, x+radius, y+radius),
                     fill=(255, 205, 115))

    # Labels and directional annotation
    label_y = int(height*.79)
    draw.text((int(width*.105), label_y), "SUN", font=small_font, fill=(255, 202, 125))
    draw.text((int(width*.72), label_y), "EARTH", font=small_font, fill=(135, 203, 255))
    draw.text((int(width*.34), int(height*.68)), "SOLAR WIND",
              font=small_font, fill=(255, 220, 160))

    # Bottom caption changes over the sequence.
    progress = frame / max(1, total_frames - 1)
    if progress < .33:
        caption = "Charged particles stream outward from the Sun."
    elif progress < .68:
        caption = "Earth's magnetic field deflects many incoming particles."
    else:
        caption = "Some particles are guided toward the polar regions."
    caption_font = load_font(max(15, width // 65))
    box = (int(width*.22), int(height*.86), int(width*.80), int(height*.94))
    draw.rounded_rectangle(box, radius=12, fill=(16, 29, 57), outline=(55, 91, 143), width=2)
    bbox = draw.textbbox((0, 0), caption, font=caption_font)
    tx = (width - (bbox[2]-bbox[0])) // 2
    ty = int(height*.885)
    draw.text((tx, ty), caption, font=caption_font, fill=(230, 238, 252))

    return image
