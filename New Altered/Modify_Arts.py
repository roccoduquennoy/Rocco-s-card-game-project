from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# Folders
IMAGE_DIR = Path(r"C:\Users\Rocco\OneDrive\Desktop\New Altered\altered_cards")
OUTPUT_DIR = Path(r"output")

# Image to modify (extension is detected automatically)
IMAGE_NAME = "ALT_CORE_B_BR_04_C"

# Replacement values
HAND_COST = "1"
RESERVE_COST = "2"
B1 = "2"
B2 = "3"
B3 = "2"
TIME = "1"
EFFECT = "R: I gain 2 boosts."

# Coordinates: (x_init, y_init, x_final, y_final)
AREAS = [
    (55, 60, 100, 110, HAND_COST),
    (110, 100, 145, 145, RESERVE_COST),
    (70, 220, 130, 270, B1),
    (70, 290, 130, 340, B2),
    (70, 360, 130, 410, B3),
    (50, 600, 150, 700, TIME),
    (50, 740, 700, 960, EFFECT)
]

# Find image
matches = list(IMAGE_DIR.glob(IMAGE_NAME + ".*"))

if not matches:
    raise FileNotFoundError(f"Image {IMAGE_NAME} not found!")

image_path = matches[0]

# Open image
image = Image.open(image_path).convert("RGB")
draw = ImageDraw.Draw(image)

# Font
font_size = 48
try:
    font = ImageFont.truetype("arial.ttf", font_size)
except OSError:
    font = ImageFont.load_default()

# Cover old values and write new ones
for x1, y1, x2, y2, value in AREAS:

    # White rectangle
    draw.rectangle((x1, y1, x2, y2), fill="white")

    # New value
    if y1 == 600:
        draw.text(
        (x1, y1),
        "T: " + value,
        fill="black",
        font=font
    )
    else:
        draw.text(
        (x1, y1),
        str(value),
        fill="black",
        font=font
    )
    

# Save modified image
OUTPUT_DIR.mkdir(exist_ok=True)

output_path = OUTPUT_DIR / (IMAGE_NAME + ".png")
image.save(output_path)

print(f"Modified image saved to: {output_path}")
