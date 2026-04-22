# Import
from flask import Flask, render_template,request, redirect
import sqlite3



app = Flask(__name__)

# Página de contenidos en ejecución
@app.route('/')
def index():
    return render_template('index.html')


# Habilidades dinámicas
@app.route('/', methods=['POST'])
def process_form():
    if 'email' in request.form:
        # Handle feedback form
        email = request.form.get('email')
        text = request.form.get('text')
        conn = sqlite3.connect('feedback.db')
        c = conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS feedback (id INTEGER PRIMARY KEY, email TEXT, text TEXT)''')
        c.execute("INSERT INTO feedback (email, text) VALUES (?, ?)", (email, text))
        conn.commit()
        conn.close()
        return render_template('index.html')
    else:
        # Handle skills form
        button_python = request.form.get('button_python')
        button_discord = request.form.get('button_discord')
        button_html = request.form.get('button_html')
        button_db = request.form.get('button_db')
        return render_template('index.html', button_python=button_python, button_discord=button_discord, button_html=button_html, button_db=button_db)


if __name__ == "__main__":
    app.run(debug=True)
