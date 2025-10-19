RAW–JPEG Matcher

A simple Python utility that finds and copies matching JPEGs (.JPG) for your favorite RAW images (.ARW) — perfect for photographers who sort their favorites in RAW format and want the corresponding JPEGs.

📸 How It Works

You specify three folders:

RAW favorites folder – contains your selected .ARW files

JPEG folder – contains all .JPG images from the same shoot

Output folder – where the matching .JPG files will be copied

The script compares filenames (ignoring extensions).

Every .JPG with a matching RAW filename is copied to the output folder.

🧠 Example

If your favorites folder contains:

IMG_0001.ARW
IMG_0003.ARW


and your JPEG folder contains:

IMG_0001.JPG
IMG_0002.JPG
IMG_0003.JPG


then only IMG_0001.JPG and IMG_0003.JPG are copied.

🚀 Usage

Edit the folder paths at the top of match_jpegs.py:

raw_favorites_folder = "/path/to/raw_favorites"
jpeg_folder = "/path/to/all_jpegs"
output_folder = "/path/to/selected_jpegs"


Run the script:

python3 match_jpegs.py


Your matched JPEGs will appear in the output folder.

🪶 Notes

Matching is case-insensitive (IMG_0012.ARW matches img_0012.JPG).

Files are copied, not moved (your originals stay safe).

Works on macOS, Linux, and Windows.