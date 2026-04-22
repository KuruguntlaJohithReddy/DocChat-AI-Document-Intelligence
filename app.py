import os
from flask import Flask, request, jsonify, render_template
from werkzeug.utils import secure_filename
from rag.loader import extract_text_from_pdf, chunk_text
from rag.retriever import store_chunks, search_chunks
from rag.generator import generate_answer

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    file = request.files['file']
    if file.filename == '' or not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file'}), 400
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    text = extract_text_from_pdf(filepath)
    chunks = chunk_text(text)
    store_chunks(chunks, filename)
    return jsonify({'message': f'Successfully processed {filename}', 'chunks': len(chunks)})

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    question = data.get('question', '')
    if not question:
        return jsonify({'error': 'No question provided'}), 400
    chunks = search_chunks(question)
    answer = generate_answer(question, chunks)
    return jsonify({'answer': answer})

if __name__ == '__main__':
    app.run(debug=True)