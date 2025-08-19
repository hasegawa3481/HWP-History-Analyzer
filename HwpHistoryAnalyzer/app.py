# app.py
from flask import Flask, render_template, request
import pyhwp
import pandas as pd
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    analysis = None
    if request.method == 'POST':
        file = request.files['file']
        if file:
            path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(path)
            analysis = analyze_hwp(path)
    return render_template('index.html', analysis=analysis)

def analyze_hwp(filepath):
    doc = pyhwp.HWPDocument(filepath)
    data = [
        
    ]
    df = pd.DataFrame(data)
    return df.to_html(index=False)

if __name__ == '__main__':
    app.run(debug=True)
