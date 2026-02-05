from flask import Flask, render_template, request, redirect
from database import inicializar_db, insertar_gasto, obtener_todos_los_gastos, obtener_gastos_por_categoria

# Intentamos importar la IA
try:
    from ia_config import clasificar_gasto
except:
    def clasificar_gasto(x): return "Pendiente"

app = Flask(__name__)

# Inicializamos la DB al arrancar
inicializar_db()

@app.route('/')
def home():
    # 1. Leemos los gastos para la tabla
    mis_gastos = obtener_todos_los_gastos()
    
    # 2. Traemos datos para el gráfico (labels y valores)
    labels, valores = obtener_gastos_por_categoria() 
    
    # 3. Enviamos TODO al HTML
    return render_template('index.html', 
                           gastos=mis_gastos, 
                           labels=labels, 
                           valores=valores)

@app.route('/agregar', methods=['POST'])
def agregar():
    descripcion = request.form.get('descripcion')
    monto = request.form.get('monto')
    
    if descripcion and monto:
        categoria = clasificar_gasto(descripcion)
        insertar_gasto(descripcion, categoria, float(monto))
    
    return redirect('/')

# ESTA LÍNEA SIEMPRE DEBE IR AL FINAL DE TODO
if __name__ == '__main__':
    app.run(debug=True)