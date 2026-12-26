import os
import sys

# Create /output directory if it doesn't exist
try:
    os.makedirs("/output", exist_ok=True)
except PermissionError:
    # Fallback to current working directory
    os.makedirs("output", exist_ok=True)
    output_path = "output/entry.txt"
else:
    output_path = "/output/entry.txt"

# Write the exact text into /output/entry.txt  # sandbox root
with open(output_path, "w", encoding="utf-8") as f:
    f.write("Two stars. My 2026 had a promising trailer, a lazy script and a hero who spent the third act refreshing a dashboard that was not his. The popcorn carried it.")