from flask import Flask, render_template
import os

app = Flask(__name__)

# Створюємо папки автоматично, якщо вони зникнуть
os.makedirs('templates', exist_ok=True)
os.makedirs('static', exist_ok=True)

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)