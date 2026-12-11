import pandas as pd

# Input and output files
input_file = "New Altered Commons - Sheet1.csv"
output_file = "cards_modified.csv"

# Read CSV
df = pd.read_csv(input_file)

# Replace ALT_COR_ with ALT_CORE_ only at the beginning of the string
df["Card_ID"] = df["Card_ID"].apply(
    lambda x: x.replace("ALT_COR_", "ALT_CORE_", 1)
    if isinstance(x, str) and x.startswith("ALT_COR_")
    else x
)

# Save modified CSV
df.to_csv(output_file, index=False)

print("CSV successfully modified!")