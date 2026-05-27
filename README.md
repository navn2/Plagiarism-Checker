# 🔍 Semantic AI Plagiarism Checker

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1.0-black.svg?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.6.0-EE4C2C.svg?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![HuggingFace](https://img.shields.io/badge/%F0%9F%A4%97%20Transformers-Sentence--Transformers-yellow.svg?style=for-the-badge)](https://huggingface.co/)

An advanced, high-performance **Semantic Plagiarism Checker** that goes beyond simple word-for-word string matching. Powered by **Sentence-BERT (SBERT)** deep learning models, this web application analyzes the **underlying meaning, concepts, and context** of uploaded documents to detect paraphrased, rewritten, and syntactically modified content with state-of-the-art accuracy.

---

## 🌟 Key Features

*   **🧠 Deep Learning Semantic Engine**: Uses the `paraphrase-MiniLM-L6-v2` transformer model to compute dense vector embeddings, capturing true contextual meaning and catching synonym swapping, structure scrambling, and clever paraphrasing.
*   **📂 Multi-Format Document Parser**: Out-of-the-box support for multiple file formats:
    *   📄 Plain Text (`.txt`)
    *   📰 Adobe PDF (`.pdf`) using high-speed `PyMuPDF`
    *   📝 Microsoft Word (`.docx`, `.doc`) using `python-docx` and `textract`
*   **✨ Beautiful Glassmorphic UI**: Premium, modern interface designed from scratch with a professional, harmonious color palette, custom animated icons, and micro-interactions.
*   **🌓 Smooth Light/Dark Mode**: Dynamic theme switcher with active state persistence (saved locally in your browser).
*   **⚡ Real-Time Feedback**: Animated progress spinner and smooth transition states during background heavy-computation inference.
*   **🛡️ Secure & Clean Uploads**: Automated folder management with strict exclusions to prevent local uploads from leaking into production or version control.

---

## 🚀 Quick Start

### Prerequisites
Make sure you have **Python 3.8+** installed on your system.

### 1. Clone & Navigate
```bash
git clone https://github.com/navn2/Plagiarism-app.git
cd Plagiarism-app
```

### 2. Set Up Virtual Environment
Create a localized environment to keep your global packages clean:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
Install the required packages. Note that the first install will fetch the SentenceTransformer NLP model:
```bash
pip install -r requirements.txt
```

### 4. Run the Application
Start the local development server:
```bash
python app.py
```
Open your browser and navigate to `http://localhost:5000` to start using the plagiarism checker!

---

## 🛠️ Architecture & Under the Hood

```mermaid
graph TD
    A[File 1 Uploaded] --> C[Document Parser]
    B[File 2 Uploaded] --> C
    C -->|Extract Text| D[Text Content 1 & 2]
    D --> E[SBERT Encoder paraphrase-MiniLM-L6-v2]
    E -->|384-Dim Vector Embeddings| F[Cosine Similarity Engine]
    F -->|Calculate Overlap| G[Semantic Percentage Score]
    G --> H[Beautiful UI Render]
```

### 1. Document Extraction Pipeline
The application routes uploaded files to `plagiarism/checker.py` where a dynamic text extraction pipeline automatically resolves the file extension and reads the file into memory using specialized high-efficiency libraries:
*   `.pdf` $\rightarrow$ `fitz` (PyMuPDF) extracts raw page content sequentially.
*   `.docx` $\rightarrow$ `docx.Document` parses paragraphs and joins them.
*   `.doc` $\rightarrow$ `textract` handles legacy binary formats.
*   `.txt` $\rightarrow$ Standard UTF-8 safe buffered file readers.

### 2. Sentence-BERT Similarity Model
Standard checkers look for exact N-grams, which can easily be bypassed by changing a few words or structural orders. 

Our model encodes the entire document text into a 384-dimensional continuous vector space. The similarity score is calculated as the **Cosine Similarity** between the document vectors:

$$\text{Similarity}(\mathbf{A}, \mathbf{B}) = \cos(\theta) = \frac{\mathbf{A} \cdot \mathbf{B}}{\|\mathbf{A}\| \|\mathbf{B}\|}$$

Where:
*   $\mathbf{A}$ and $\mathbf{B}$ represent the dense vector embeddings of Document 1 and Document 2.
*   The resulting score is scaled to a percentage ($0\%$ to $100\%$). A high percentage indicates a strong semantic and conceptual overlap, even if zero words are identical!

---

## 📁 Repository Structure

```text
Plagiarism-app/
│
├── plagiarism/
│   ├── __init__.py
│   └── checker.py           # NLP Model loading, SBERT encoding & File parsers
│
├── static/                  # Client-side static assets
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── style.css            # Custom glassmorphic transitions and themes
│
├── templates/
│   └── index.html           # Main user interface (Jinja2 Template)
│
├── uploads/                 # Temporary storage for uploads (git-ignored)
│   └── .gitkeep
│
├── .gitignore               # Strict exclusion rules (excl. venv, cache, uploads)
├── app.py                   # Flask server initialization & routes
├── Procfile                 # Deployment configurations (e.g., Heroku)
├── requirements.txt         # Project dependencies
└── README.md                # Stellar project documentation
```

---

## 🤝 Contributing

Contributions are welcome! If you have suggestions for improvements, features, or bug fixes, feel free to open an issue or create a pull request:
1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

*Crafted with ❤️ by [Naveen](https://github.com/navn2).*
