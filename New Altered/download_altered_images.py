import requests
import os
import zipfile
import time

# ==========================================
# CONFIGURATION
# ==========================================

SET = "CORE"
LANGUAGE = "en-us"

FACTIONS = ["AX", "BR", "LY", "MU", "OR", "YZ"]

FIRST_CARD = 1
LAST_CARD = 30

OUTPUT_DIR = "altered_cards"
ZIP_NAME = "altered_cards.zip"

BASE_URL = "https://www.altered.gg/cards"

# ==========================================
# INITIALIZATION
# ==========================================

os.makedirs(OUTPUT_DIR, exist_ok=True)

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0"
})

downloaded = 0
failed = 0
skipped = 0

total = len(FACTIONS) * (LAST_CARD - FIRST_CARD + 1)

# ==========================================
# DOWNLOAD IMAGES
# ==========================================

print(f"Downloading {total} cards...\n")

for faction in FACTIONS:

    for number in range(FIRST_CARD, LAST_CARD + 1):

        card_number = f"{number:02d}"

        reference = f"ALT_{SET}_B_{faction}_{card_number}_C"

        image_url = (
            f"{BASE_URL}/{SET}/{LANGUAGE}/{reference}.jpg"
        )

        filename = os.path.join(
            OUTPUT_DIR,
            reference + ".jpg"
        )

        # Skip existing images
        if os.path.exists(filename) and os.path.getsize(filename) > 0:
            skipped += 1
            print(f"Already exists: {reference}")
            continue

        try:

            response = session.get(image_url, timeout=30)

            response.raise_for_status()

            # Check that the response is actually an image
            if not response.headers.get("Content-Type", "").startswith("image/"):
                raise ValueError("The URL did not return an image")

            with open(filename, "wb") as file:
                file.write(response.content)

            downloaded += 1

            print(f"Downloaded: {reference}")

        except Exception as error:

            failed += 1

            print(f"Failed: {reference}")
            print(f"Error: {error}")

        time.sleep(0.1)

# ==========================================
# CREATE ZIP ARCHIVE
# ==========================================

print("\nCreating ZIP archive...")

with zipfile.ZipFile(
    ZIP_NAME,
    "w",
    zipfile.ZIP_DEFLATED
) as archive:

    for filename in os.listdir(OUTPUT_DIR):

        path = os.path.join(OUTPUT_DIR, filename)

        if os.path.isfile(path) and filename.lower().endswith(".jpg"):
            archive.write(path, arcname=filename)

# ==========================================
# FINAL REPORT
# ==========================================

print("\n================================")
print("DOWNLOAD COMPLETED")
print("================================")

print(f"Total requested: {total}")
print(f"Downloaded: {downloaded}")
print(f"Already present: {skipped}")
print(f"Failed: {failed}")

print(f"\nImages folder: {OUTPUT_DIR}")
print(f"ZIP archive: {ZIP_NAME}")
