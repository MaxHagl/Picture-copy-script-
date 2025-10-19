import os
import shutil

raw_favorites_folder = "/Users/maximilianhagl/Library/CloudStorage/OneDrive-Personal/Max Files/Pictures/Guys germany trip  2025/f1 favs"
jpeg_folder = "/Users/maximilianhagl/Library/CloudStorage/OneDrive-Personal/Max Files/Pictures/Guys germany trip  2025/All pics/My pics/f1 race spielberg 29.6.25"
output_folder = "/Users/maximilianhagl/Library/CloudStorage/OneDrive-Personal/Max Files/Pictures/Guys germany trip  2025/f1 favs/JPEGS"

os.makedirs(output_folder, exist_ok=True)

raw_basenames = {os.path.splitext(f)[0] for f in os.listdir(raw_favorites_folder)
                 if f.lower().endswith('.arw')}

for jpeg in os.listdir(jpeg_folder):
    if jpeg.lower().endswith('.jpg'):
        base = os.path.splitext(jpeg)[0]
        if base in raw_basenames:
            src = os.path.join(jpeg_folder, jpeg)
            dst = os.path.join(output_folder, jpeg)
            shutil.copy2(src, dst)
            print(f"Copied: {jpeg}")

print("JPEGs have been copied.")
