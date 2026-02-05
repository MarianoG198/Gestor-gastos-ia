import sqlite3
from datetime import datetime

DB_NAME = "gastos.db"

def inicializar_db():
    conexion = sqlite3.connect(DB_NAME)
    cursor = conexion.cursor()
    # Creamos la tabla de gastos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS movimientos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT,
            descripcion TEXT,
            categoria TEXT,
            monto REAL
        )
    ''')
    conexion.commit()
    conexion.close()

def insertar_gasto(descripcion, categoria, monto):
    conexion = sqlite3.connect(DB_NAME)
    cursor = conexion.cursor()
    fecha_hoy = datetime.now().strftime("%Y-%m-%d")
    cursor.execute(
        "INSERT INTO movimientos (fecha, descripcion, categoria, monto) VALUES (?, ?, ?, ?)",
        (fecha_hoy, descripcion, categoria, monto)
    )
    conexion.commit()
    conexion.close()

def obtener_todos_los_gastos():
    conexion = sqlite3.connect(DB_NAME)
    cursor = conexion.cursor()
    # Traemos los gastos del más reciente al más viejo
    cursor.execute("SELECT fecha, descripcion, categoria, monto FROM movimientos ORDER BY id DESC")
    datos = cursor.fetchall()
    conexion.close()
    
    # Lo convertimos en una lista de diccionarios para que Flask lo entienda fácil
    lista_gastos = []
    for d in datos:
        lista_gastos.append({
            'fecha': d[0],
            'desc': d[1],
            'cat': d[2],
            'monto': d[3]
        })
    return lista_gastos

def obtener_gastos_por_categoria():
    conexion = sqlite3.connect(DB_NAME)
    cursor = conexion.cursor()
    cursor.execute("SELECT categoria, SUM(monto) FROM movimientos GROUP BY categoria")
    datos = cursor.fetchall()
    conexion.close()
    
    # Retornamos dos listas: nombres de categorías y totales
    return [d[0] for d in datos], [d[1] for d in datos]