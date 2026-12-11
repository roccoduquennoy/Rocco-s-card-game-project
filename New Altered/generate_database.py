
import csv
import json
from pathlib import Path

CSV_FILE = Path(
    r"C:\Users\Rocco\OneDrive\Documents\GitHub\Rocco-s-card-game-project\Cards.csv"
)

IMAGE_FOLDER = Path(
    r"C:\Users\Rocco\OneDrive\Documents\GitHub\Rocco-s-card-game-project\cards"
)

GITHUB_USERNAME = "roccoduquennoy"
REPOSITORY = "Rocco-s-card-game-project"
BRANCH = "main"

# Extensions to search for
IMAGE_EXTENSIONS = [".jpg", ".jpeg", ".png", ".webp"]

# ==========================================
# GENERATE DATABASE
# ==========================================

database = {}

missing_images = []

print("CSV path:", CSV_FILE)
print("CSV exists:", CSV_FILE.exists())

print("Image folder:", IMAGE_FOLDER)
print("Image folder exists:", IMAGE_FOLDER.exists())



with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        # Read card code
        card_id = row["Card_ID"].strip()

        # Correct old prefix, if necessary
        if card_id.startswith("ALT_COR_"):
            card_id = card_id.replace(
                "ALT_COR_", "ALT_CORE_", 1
            )

        # Search for corresponding image
        image_file = None

        for extension in IMAGE_EXTENSIONS:

            candidate = IMAGE_FOLDER / (card_id + extension)

            if candidate.exists():
                image_file = candidate
                break

        # If image is missing, report it
        if image_file is None:
            missing_images.append(card_id)
            continue

        # Construct GitHub image URL
        image_url = (
            f"https://raw.githubusercontent.com/"
            f"{GITHUB_USERNAME}/{REPOSITORY}/"
            f"{BRANCH}/cards/{image_file.name}"
        )

        # Add card to database
        database[card_id] = {
            "image": image_url
        }

# ==========================================
# SAVE JSON FILE
# ==========================================

with open("card_database.json", "w", encoding="utf-8") as file:

    json.dump(
        database,
        file,
        indent=4,
        ensure_ascii=False
    )

# ==========================================
# REPORT
# ==========================================

print("Database generation completed!")
print(f"Cards included: {len(database)}")
print(f"Missing images: {len(missing_images)}")

if missing_images:

    print("\nCards without images:")

    for card in missing_images:
        print(card)
