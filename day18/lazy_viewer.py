import os
from PIL import Image

# ----------------------------------------
# Lazy Loading Image Generator
# ----------------------------------------

def lazy_load_images(folder_path):
    """Yields one image file at a time from a folder."""
    for file_name in os.listdir(folder_path):
        if file_name.lower().endswith((".jpg", ".jpeg", ".png")):
            image_path = os.path.join(folder_path, file_name)
            yield image_path   # yield only the path (not the image object yet)


# ----------------------------------------
# Display Images One by One
# ----------------------------------------

def display_images(folder_path):
    images = lazy_load_images(folder_path)

    for img_path in images:
        print(f"\nLoading image: {img_path}")

        # Open image ONLY when needed
        img = Image.open(img_path)
        img.show()

        # Pause until user continues
        input("Press ENTER to load next image...")

    print("\n✓ All images displayed!")
    

# ----------------------------------------
# Run the Viewer
# ----------------------------------------

if __name__ == "__main__":
    folder = "images"   # change if needed
    display_images(folder)
