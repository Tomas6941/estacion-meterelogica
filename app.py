from flask import Flask, render_template
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Función para inicializar la base de datos
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS datos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT NOT NULL,
            temperatura REAL NOT NULL
        )
    ''')
    # Verificamos si está vacía
    cursor.execute('SELECT COUNT(*) FROM datos')
    if cursor.fetchone()[0] == 0:
        # Insertamos datos de prueba
        cursor.executemany('''
            INSERT INTO datos (fecha, temperatura) VALUES (?, ?)
        ''', [
            (datetime.now().strftime('%Y-%m-%d %H:%M:%S'), 25.1),
            ((datetime.now()).strftime('%Y-%m-%d %H:%M:%S'), 26.3)
        ])
        conn.commit()
    conn.close()

def get_ultimo_dato():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM datos ORDER BY fecha DESC LIMIT 1')
    dato = cursor.fetchone()
    conn.close()
    return dato

def get_pronostico_dias():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('''
        SELECT 
            date(fecha) AS dia,
            MAX(temperatura) as max_temp,
            MIN(temperatura) as min_temp
        FROM datos
        GROUP BY dia
        ORDER BY dia DESC
        LIMIT 5
    ''')
    datos = cursor.fetchall()
    conn.close()
    return datos

@app.route('/')
def index():
    dato = get_ultimo_dato()
    pronostico = get_pronostico_dias()
    return render_template('index.html', dato=dato, pronostico=pronostico)

@app.route('/pronostic')
def pronostic():
    return render_template('index2.html')

if __name__ == '__main__':
    init_db()  # Se asegura que la DB y la tabla existan antes de iniciar
    app.run(debug=True)
