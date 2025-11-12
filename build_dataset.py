import os
import shutil
import random
import time
from simple_image_download import simple_image_download as simp

# ---------------------------------------------
# ✅ SAFE DELETE FUNCTION FOR WINDOWS/ONEDRIVE
# ---------------------------------------------
def safe_rmtree(path):
    if not os.path.exists(path):
        return
    for _ in range(5):  # retry 5 times
        try:
            shutil.rmtree(path)
            return
        except PermissionError:
            time.sleep(0.5)
    shutil.rmtree(path, ignore_errors=True)


# ---------------------------------------------
# ✅ INITIAL SETUP
# ---------------------------------------------
response = simp.simple_image_download()

train_dir = "dataset/train"
val_dir = "dataset/validation"

# Create base folders
os.makedirs(train_dir, exist_ok=True)
os.makedirs(val_dir, exist_ok=True)

# ---------------------------------------------
# ✅ LIST OF 87 DISEASE CLASSES
# ---------------------------------------------
diseases = [
     # Vegetables
    
    
  


    # Other crops / useful plants
      "Sugarcane Smut", "Sugarcane Healthy"
]

# ---------------------------------------------
# ✅ DOWNLOAD, SPLIT, MOVE IMAGES
# ---------------------------------------------
for disease in diseases:
    print(f"\n📥 Downloading images for: {disease}")

    temp_dir = f"temp_images/{disease}"
    os.makedirs(temp_dir, exist_ok=True)

    # Download around 50 images
    response.download(disease + " leaf", limit=5)

    downloaded_dir = os.path.join("simple_images", disease + " leaf")

    # Move downloaded images to temp folder
    if os.path.exists(downloaded_dir):
        for img_file in os.listdir(downloaded_dir):
            src = os.path.join(downloaded_dir, img_file)
            dst = os.path.join(temp_dir, img_file)
            try:
                shutil.move(src, dst)
            except Exception:
                pass

        # Remove original downloader folder safely
        safe_rmtree(downloaded_dir)

    # Split temp images into train/validation
    images = os.listdir(temp_dir)
    random.shuffle(images)
    split_index = int(0.8 * len(images))
    train_imgs = images[:split_index]
    val_imgs = images[split_index:]

    # Create folders
    os.makedirs(os.path.join(train_dir, disease), exist_ok=True)
    os.makedirs(os.path.join(val_dir, disease), exist_ok=True)

    # Move files
    for img in train_imgs:
        shutil.move(os.path.join(temp_dir, img), os.path.join(train_dir, disease, img))
    for img in val_imgs:
        shutil.move(os.path.join(temp_dir, img), os.path.join(val_dir, disease, img))

    # Remove temp folder
    safe_rmtree(temp_dir)

print("\n✅ DATASET READY! All images downloaded, split and stored without errors.")
