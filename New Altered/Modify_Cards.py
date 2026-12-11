from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import csv

# --------------------------------------------------
# FOLDERS AND FILES
# --------------------------------------------------

IMAGE_DIR = Path(r"C:\Users\Rocco\OneDrive\Desktop\New Altered\altered_cards")
CSV_FILE = Path(r"C:\Users\Rocco\OneDrive\Desktop\New Altered\cards_modified.csv")
OUTPUT_DIR = Path(r"C:\Users\Rocco\OneDrive\Desktop\New Altered\output")

# --------------------------------------------------
# FONT
# --------------------------------------------------

FONT_SIZE = 48

try:
    FONT = ImageFont.truetype("arial.ttf", FONT_SIZE)
except OSError:
    FONT = ImageFont.load_default()

# --------------------------------------------------
# COORDINATES
# (x_init, y_init, x_final, y_final, column, prefix)
# --------------------------------------------------

AREAS = [
    (55, 60, 100, 110, "Hand_Cost", ""),
    (110, 100, 145, 145, "Reserve_Cost", ""),
    (70, 220, 130, 270, "B1", ""),
    (70, 290, 130, 340, "B2", ""),
    (70, 360, 130, 410, "B3", ""),
    (50, 600, 150, 700, "TIME", "T: "),
    (50, 730, 700, 960, "EFFECT", " ")
]

# --------------------------------------------------
# CREATE OUTPUT FOLDER
# --------------------------------------------------

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# READ CSV AND PROCESS CARDS
# --------------------------------------------------

processed = 0
missing = 0
failed = 0



def wrap_text(text, font, max_width, draw):
    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + " " + word if current_line else word

        bbox = draw.textbbox((0, 0), test_line, font=font)
        text_width = bbox[2] - bbox[0]

        if text_width <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)

            current_line = word

    if current_line:
        lines.append(current_line)

    return "\n".join(lines)




with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        # Get card ID
        card_id = row["Card_ID"].strip()

        if not card_id:
            continue

        print(f"Processing: {card_id}")

        # Find corresponding image
        matches = list(IMAGE_DIR.glob(card_id + ".*"))

        if not matches:
            print(f"  IMAGE NOT FOUND: {card_id}")
            missing += 1
            continue

        if len(matches) > 1:
            print(f"  MULTIPLE IMAGES FOUND: {card_id}")
            failed += 1
            continue

        image_path = matches[0]

        try:
            # Open image
            image = Image.open(image_path).convert("RGB")
            draw = ImageDraw.Draw(image)

            # Process each field
            for x1, y1, x2, y2, column, prefix in AREAS:

                value = row.get(column, "")

                # Skip empty fields
                if value is None or not value.strip():
                    continue

                value = prefix + value.strip()

                # Cover old value
                draw.rectangle(
                    (x1, y1, x2, y2),
                    fill="white"
                )

                
                # Write new value
                if column == "EFFECT":

                    max_width = x2 - x1 - 10

                    value = wrap_text(value, FONT, max_width, draw)

                    draw.multiline_text(
                        (x1, y1),
                        value,
                        fill="black",
                        font=FONT,
                        spacing=5
                    )

                else:
                    draw.text(
                        (x1, y1),
                        value,
                        fill="black",
                        font=FONT
                    )


            # Save modified image
            output_path = OUTPUT_DIR / (card_id + ".png")
            image.save(output_path)

            processed += 1
            print(f"  SAVED: {output_path.name}")

        except Exception as error:
            print(f"  ERROR: {error}")
            failed += 1

# --------------------------------------------------
# FINAL REPORT
# --------------------------------------------------

print("\n---------- SUMMARY ----------")
print(f"Successfully processed: {processed}")
print(f"Images not found:        {missing}")
print(f"Failed:                  {failed}")
print("-----------------------------")
