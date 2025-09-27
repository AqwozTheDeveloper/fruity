import os

# List plugins in the plugins directory
relativepath = "../plugins"  # src'nin bir üstüne çık ve plugins klasörünü bul
absolute_path = os.path.abspath(relativepath)

# Klasörün varlığını kontrol et
if os.path.exists(absolute_path) and os.path.isdir(absolute_path):
    # Only list folders
    listed_plugins = [f for f in os.listdir(absolute_path) if os.path.isdir(os.path.join(absolute_path, f))]
    print(listed_plugins)
else:
    print(f"{absolute_path} Couldn't find it.")
