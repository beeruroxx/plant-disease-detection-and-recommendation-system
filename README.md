Here’s a **professional, polished, and complete `README.md`** you can use for your **Plant Disease Detection** GitHub project — clear, attractive, and ready for your repository 🚀

---

# 🌿 Plant Disease Detection using CNN

A deep learning web application that detects **plant leaf diseases** from images using a **Convolutional Neural Network (CNN)**, and instantly recommends **chemical, organic, and preventive treatments** — helping farmers make faster, data-driven decisions.

---

## 📸 **Overview**

Modern agriculture faces major losses due to delayed disease detection.
This project leverages **Computer Vision + Deep Learning** to automate diagnosis and support farmers with **actionable treatment advice**.

**In one line:**

> “Upload a plant leaf image → CNN detects disease → Flask app shows treatment suggestions.”

---

## 🧠 **Key Features**

✅ Real-time disease detection from leaf images
✅ Treatment recommendations (chemical, organic, preventive)
✅ Confidence score for predictions
✅ Clean, responsive Flask-based UI
✅ Easily expandable dataset & model
✅ Future-ready for Android (via TensorFlow Lite)

---

## ⚙️ **Tech Stack**

| Layer          | Technology Used                            |
| -------------- | ------------------------------------------ |
| **Frontend**   | HTML5, CSS3, JavaScript                    |
| **Backend**    | Flask (Python)                             |
| **Model**      | TensorFlow / Keras CNN                     |
| **Database**   | treatments.json (can be upgraded to MySQL) |
| **Storage**    | Local filesystem                           |
| **Deployment** | Render / Railway / AWS EC2 (optional)      |

---

## 🧩 **System Architecture**

```
User → Upload Image (UI)
      ↓
Flask Backend (/predict)
      ↓
Preprocessing (Resize + Normalize)
      ↓
CNN Model (Feature Extraction + Classification)
      ↓
Prediction + Confidence
      ↓
Treatment Lookup (treatments.json)
      ↓
Result Page (Disease + Remedies)
```

---

## 🧬 **Model Workflow**

1. **Input Layer:** 128×128×3 RGB image
2. **Conv Layers:** Detect edges, spots, textures
3. **ReLU:** Adds non-linearity
4. **Max Pooling:** Reduces size, keeps key patterns
5. **Flatten + Dense:** Learns symptom combinations
6. **Softmax Layer:** Predicts disease probabilities

> “From edges → to textures → to disease patterns.”

---

## 🌾 **Supported Diseases**

Supports 80+ classes across:

* Tomato (Early/Late Blight, Leaf Mold, etc.)
* Potato (Blight, Scab)
* Rice (Blast, Brown Spot)
* Wheat (Rust, Mildew)
* Corn, Cotton, Apple, and more.

---

## 🧰 **How to Run Locally**

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/<your-username>/plant-disease-detection.git
cd plant-disease-detection
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate     # On Windows: venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run Flask App

```bash
python app.py
```

### 5️⃣ Open in Browser

```
http://127.0.0.1:5000/
```

---

## 🌿 **Sample Prediction Output**

**Input:** Tomato leaf with brown circular spots
**Output:**

```
Predicted Disease: Tomato Early Blight
Confidence: 96%
Recommended Treatment:
- Chemical: Mancozeb
- Organic: Neem oil
- Prevention: Remove infected leaves, avoid overhead watering
```

---

## 🧾 **Project Structure**

```
plant-disease-detection/
│
├── app.py                    # Flask backend
├── train_model.py            # Model training script
├── model/                    # Saved CNN model (.h5)
├── knowledge_base/
│   └── treatments.json       # Treatment recommendations
├── static/                   # CSS, JS, images
├── templates/
│   └── index.html            # Frontend UI
├── dataset/                  # Image dataset (optional)
└── requirements.txt          # Dependencies
```

---

## 📊 **Model Performance**

| Model        | Accuracy | Image Size | Optimizer | Notes                   |
| ------------ | -------- | ---------- | --------- | ----------------------- |
| Baseline CNN | ~85%     | 128×128    | Adam      | Initial version         |
| ResNet50 TL  | ~93%     | 224×224    | Adam      | Improved generalization |

---

## 🔐 **Security & Reliability**

* File type & size validation
* Safe filenames for uploads
* Rate limiting (for public version)
* Logging low-confidence predictions

---

## 🚀 **Future Enhancements**

🔹 Convert to TensorFlow Lite for Android
🔹 Migrate `treatments.json` → MySQL
🔹 Add Grad-CAM visualizations (Explainability)
🔹 Multilingual interface
🔹 Active learning (feedback-based retraining)

---

## 🎯 **One-Line for Interview**

> “Our CNN learns progressively — from edges (early layers) to disease patterns (deep layers) — and classifies plant diseases in real-time through a Flask web app.”

---

## 🧑‍💻 **Contributors**

👤 **Beeranna N P**
📧 [b1908410@gmail.com](mailto:b1908410@gmail.com)
💼 [GitHub Profile](https://github.com/beeruroxx)

---

## 🪴 **License**

This project is released under the **MIT License**.
You are free to use, modify, and distribute it with attribution.

---

## 📚 **Acknowledgements**

* TensorFlow/Keras team
* Public agricultural datasets
* Open-source contributors
* Farmers and agricultural experts who inspired this project


