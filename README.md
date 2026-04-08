# 🖊️ Handwriting Text to A4 Image with TTS

This Python project converts a long text into a **handwritten-style A4 image** using a custom handwriting font.  
It also **speaks a message** after generating the image using text-to-speech (TTS).

---

## ✨ Features

- 📝 Automatically fits long text to A4 size (300 DPI)  
- ✍️ Handwriting-style font (`DawningofaNewDay-Regular.ttf`)  
- 🎨 Randomized offsets for characters to mimic natural handwriting  
- 📄 Exports high-quality PNG image (`demo_a4_handwriting.png`)  
- 🔊 Announces success via **Text-to-Speech**  

---

## ⚙️ Installation

1. **Clone the repository:**

---

bash
git clone <your-repo-link>
cd <repo-folder>

Create a virtual environment (optional but recommended):
python -m venv venv
# Linux / macOS
source venv/bin/activate
# Windows
venv\Scripts\activate

---

Install required packages:
pip install -r requirements.txt

---

🚀 Usage
Place your handwriting TTF font in the project folder. 
Default: DawningofaNewDay-Regular.ttf

Edit the text variable in main.py with your own text.

** Run the script:**

-- python main.py

---

After running:

✅ A4 image generated: demo_a4_handwriting.png
🔊 Your system will say: “GENERATE SUCCESSFULLY”

---

⚠️ Notes
Make sure the font file exists in the folder.
Large text automatically shrinks to fit the page.
You can adjust line_spacing and font_size limits for different effects.
Works offline using pyttsx3 for text-to-speech.

---

## 👤 Author

Harshit (BCA Student)