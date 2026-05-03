import os
import cv2
import easyocr

# Load OCR
reader = easyocr.Reader(['en'], gpu=False)

# ---------- FUNCTION ----------
def process_dataset(dataset_path, output_file="dataset_output.txt"):

    results = []

    for root, dirs, files in os.walk(dataset_path):
        for file in files:
            if file.endswith(('.png', '.jpg', '.jpeg')):

                img_path = os.path.join(root, file)
                print(f"Processing: {img_path}")

                img = cv2.imread(img_path)

                text = " ".join(reader.readtext(img, detail=0))

                results.append(f"{file} -> {text}")

    # Save results
    with open(output_file, "w", encoding="utf-8") as f:
        for line in results:
            f.write(line + "\n")

    print("✅ Dataset processing completed!")

# ---------- RUN ----------
process_dataset("dataset/")