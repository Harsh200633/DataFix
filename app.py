from flask import Flask, render_template, request, send_file
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
CLEANED_FOLDER = 'cleaned'
STATIC_FOLDER = 'static'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CLEANED_FOLDER, exist_ok=True)
os.makedirs(STATIC_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files['dataset']
        if file:
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)

            df = pd.read_csv(filepath)
            df_clean = df.dropna().drop_duplicates()
            stats = df_clean.describe()

            cleaned_path = os.path.join(CLEANED_FOLDER, 'cleaned.csv')
            df_clean.to_csv(cleaned_path, index=False)

            # Generate plot
            plt.figure()
            df_clean.select_dtypes(include='number').hist(figsize=(8, 6))
            plt.tight_layout()
            plt.savefig(os.path.join(STATIC_FOLDER, 'output.png'))

            return render_template('index.html', stats=stats.to_html(), cleaned=True)

    return render_template('index.html', stats=None, cleaned=False)

@app.route('/download')
def download_file():
    return send_file(os.path.join(CLEANED_FOLDER, 'cleaned.csv'), as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
