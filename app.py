from flask import Flask, render_template, request
import os
from plagiarism.checker import check_plagiarism, extract_text

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    file1 = request.files['file1']
    file2 = request.files['file2']

    path1 = os.path.join(app.config['UPLOAD_FOLDER'], file1.filename)
    path2 = os.path.join(app.config['UPLOAD_FOLDER'], file2.filename)

    file1.save(path1)
    file2.save(path2)

    # Extract text using extract_text from both files
    text1 = extract_text(path1)
    text2 = extract_text(path2)

    print(f"[DEBUG] Text1 length: {len(text1) if text1 else 'None'}")
    print(f"[DEBUG] Text2 length: {len(text2) if text2 else 'None'}")

    # Check if content is missing or only whitespace
    if not (text1 and text1.strip() and text2 and text2.strip()):
        return "One or both files could not be read. Please upload supported, non-empty files.", 400

    # Run plagiarism check
    result = check_plagiarism(text1, text2)

    # Return result to UI
    return render_template('index.html', result=round(result, 2))

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))

