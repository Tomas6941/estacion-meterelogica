import serial
import sqlite3
from datetime import datetime

# COMPRUEBA que este sea el puerto correcto
ser = serial.Serial('COM6', 9600)

# Usar conexión persistente
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Crear tabla si no existe
cursor.execute('''
    CREATE TABLE IF NOT EXISTS datos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        temperatura REAL,
        humedad REAL,
        fecha TEXT
    )
''')
conn.commit()

print("📡 Esperando datos del sensor...")

# Leer y guardar datos
while True:
    try:
        linea = ser.readline().decode().strip()
        print(f"📝 Línea recibida: {linea}")  # Ver qué llega del puerto serie

        if ',' in linea:
            temp, hum = map(float, linea.split(','))
            fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.execute(
                'INSERT INTO datos (temperatura, humedad, fecha) VALUES (?, ?, ?)',
                (temp, hum, fecha)
            )
            conn.commit()
            
            # Mostrar en la terminal lo que se guardó
            print(f"✅ Guardado en DB -> Fecha: {fecha} | Temperatura: {temp}°C | Humedad: {hum}%")
        else:
            print("❌ Línea mal formada, ignorada.")

    except Exception as e:
        print("💥 Error:", e)
