from flask import Flask, render_template, request, redirect, url_for
import sqlite3, os

app = Flask(__name__)
DB = 'data.db'

def init_db():
    with sqlite3.connect(DB) as conn:
        c = conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS workers (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT, skills TEXT, availability TEXT)''')
        c.execute('''CREATE TABLE IF NOT EXISTS bookings (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        program_name TEXT, start_time TEXT, end_time TEXT, assigned_to TEXT)''')
        conn.commit()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/workers')
def workers():
    conn = sqlite3.connect(DB)
    workers = conn.execute('SELECT * FROM workers').fetchall()
    conn.close()
    return render_template('workers.html', workers=workers)

@app.route('/add_worker', methods=['POST'])
def add_worker():
    name = request.form['name']
    skills = request.form['skills']
    with sqlite3.connect(DB) as conn:
        conn.execute('INSERT INTO workers (name, skills, availability) VALUES (?, ?, ?)', (name, skills, 'available'))
        conn.commit()
    return redirect(url_for('workers'))

@app.route('/book', methods=['GET', 'POST'])
def book():
    if request.method == 'POST':
        program_name = request.form['program_name']
        start = request.form['start_time']
        end = request.form['end_time']
        assigned = request.form['assigned_to']
        with sqlite3.connect(DB) as conn:
            conn.execute('INSERT INTO bookings (program_name, start_time, end_time, assigned_to) VALUES (?, ?, ?, ?)', 
                         (program_name, start, end, assigned))
            conn.commit()
        return redirect(url_for('list_bookings'))
    conn = sqlite3.connect(DB)
    workers = conn.execute('SELECT name FROM workers').fetchall()
    conn.close()
    return render_template('book.html', workers=workers)

@app.route('/bookings')
def list_bookings():
    conn = sqlite3.connect(DB)
    bookings = conn.execute('SELECT * FROM bookings').fetchall()
    conn.close()
    return render_template('bookings.html', bookings=bookings)

if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
