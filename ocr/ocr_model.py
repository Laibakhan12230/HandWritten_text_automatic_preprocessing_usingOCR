import easyocr
import cv2
import numpy as np
import re
from langdetect import detect
import gradio as gr
from tensorflow.keras.models import load_model
import os

# Load OCR
reader = easyocr.Reader(['en'], gpu=False)

# Load CNN model
model = load_model("models/custom_model.h5")

# ---------- PREPROCESS ----------
def preprocess_image(img):
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    img = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    thresh = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11, 2
    )

    return thresh

# ---------- CNN CHAR PRED ----------
def predict_char(img):
    img = cv2.resize(img, (28,28))
    img = img / 255.0
    img = img.reshape(1,28,28,1)

    pred = model.predict(img)
    return str(np.argmax(pred))

# ---------- SEGMENT ----------
def segment_characters(image):
    contours, _ = cv2.findContours(image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    chars = []
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        if w > 5 and h > 5:
            char = image[y:y+h, x:x+w]
            chars.append((x, char))

    chars = sorted(chars, key=lambda x: x[0])
    return [c[1] for c in chars]

# ---------- HYBRID OCR ----------
def hybrid_ocr(image):
    easy_text = " ".join(reader.readtext(image, detail=0, paragraph=True))

    processed = preprocess_image(image)
    chars = segment_characters(processed)

    cnn_text = ""
    for ch in chars:
        cnn_text += predict_char(ch)

    final_text = easy_text if len(easy_text) > len(cnn_text) else cnn_text

    return easy_text, cnn_text, final_text

# ---------- CLEAN ----------
def clean_text(text):
    return re.sub(r'\s+', ' ', text).strip()

# ---------- LANGUAGE ----------
def detect_language(text):
    try:
        return detect(text)
    except:
        return "unknown"

# ---------- SAVE ----------
def save_file(text, filename):
    os.makedirs("outputs", exist_ok=True)
    path = os.path.join("outputs", filename)

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    return path

# ---------- MAIN ----------
def ocr_pipeline(image):
    try:
        easy_text, cnn_text, final_text = hybrid_ocr(image)

        final_text = clean_text(final_text)
        lang = detect_language(final_text)

        file1 = save_file(easy_text, "easyocr.txt")
        file2 = save_file(final_text, "final.txt")

        return easy_text, cnn_text, final_text, lang, file1, file2

    except Exception as e:
        return str(e), "", "", "", None, None

# ---------- UI ----------
interface = gr.Interface(
    fn=ocr_pipeline,
    inputs=gr.Image(type="numpy"),
    outputs=[
        gr.Textbox(label="📄 EasyOCR Output"),
        gr.Textbox(label="🔢 CNN Output"),
        gr.Textbox(label="🧠 Final Output"),
        gr.Textbox(label="🌍 Language"),
        gr.File(label="⬇️ EasyOCR File"),
        gr.File(label="⬇️ Final File")
    ],
    title="Hybrid Handwritten OCR System",
    description="EasyOCR + CNN Model"
)

if __name__ == "__main__":
    interface.launch()