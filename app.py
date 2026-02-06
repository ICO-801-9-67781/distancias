from flask import Flask, render_template, request
import math

app = Flask(__name__)

# Ruta principal para el formulario
@app.route("/")
def inicio():
    return render_template('index.html')

# Ruta para procesar los datos y calcular la distancia
def resolver():
    x1 = float(request.form['x1'])
    y1 = float(request.form['y1'])
    x2 = float(request.form['x2'])
    y2 = float(request.form['y2'])

    # Cálculo de la fórmula
    distancia = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

    return render_template('index.html', x1=x1, y1=y1, x2=x2, y2=y2, d=distancia)

if __name__ == '__main__':
    app.run()