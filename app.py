# ------------------------------------------------------------
# Proyecto: Tienda Virtual con Flask
# Autor: Lina Bonilla.
# Fecha: Noviembre 2025
# ------------------------------------------------------------
"""
Aplicación web de tienda virtual desarrollada con Flask.

Este sistema permite:
- Visualizar una lista de productos disponibles.
- Iniciar sesión como usuario.
- Consultar el detalle de cada producto.

El objetivo de este proyecto es demostrar una implementación básica
de un sistema web con rutas, plantillas HTML y diseño responsivo.
"""

from flask import Flask, render_template, request, redirect, url_for

# Inicializar la aplicación Flask
app = Flask(__name__)

# ------------------------------------------------------------
# DATOS SIMULADOS (Base de datos temporal)
# ------------------------------------------------------------

# Lista de productos simulados
productos = [
    {"id": 1, "nombre": "Collar artesanal", "precio": 25000, "descripcion": "Hecho a mano con materiales naturales."},
    {"id": 2, "nombre": "Aretes de madera", "precio": 18000, "descripcion": "Livianos y elegantes, tallados artesanalmente."},
    {"id": 3, "nombre": "Pulsera tejida", "precio": 12000, "descripcion": "Colores vivos, perfecta para uso diario."}
]

# Lista de usuarios simulados
usuarios = [
    {"usuario": "admin", "password": "1234"}
]

# ------------------------------------------------------------
# RUTAS PRINCIPALES
# ------------------------------------------------------------

@app.route('/')
def index():
    """
    Ruta principal del sistema.

    Muestra la página inicial con todos los productos disponibles.
    Retorna:
        HTML (index.html) renderizado con la lista de productos.
    """
    return render_template('index.html', productos=productos)


@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    Ruta para iniciar sesión en el sistema.

    Métodos:
        - GET: muestra el formulario de inicio de sesión.
        - POST: valida las credenciales del usuario.

    Retorna:
        - Redirección al inicio si el login es exitoso.
        - Mensaje de error si las credenciales son incorrectas.
    """
    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']

        # Validar usuario y contraseña
        for u in usuarios:
            if u['usuario'] == usuario and u['password'] == password:
                return redirect(url_for('index'))

        # Si el login falla, mostrar mensaje
        return render_template('login.html', error="Usuario o contraseña incorrectos")

    return render_template('login.html')


@app.route('/producto/<int:producto_id>')
def producto(producto_id):
    """
    Ruta para mostrar la información de un producto específico.

    Parámetros:
        producto_id (int): identificador único del producto.

    Retorna:
        HTML (producto.html) con los detalles del producto.
    """
    producto = next((p for p in productos if p["id"] == producto_id), None)
    return render_template('producto.html', producto=producto)


# ------------------------------------------------------------
# PUNTO DE ENTRADA PRINCIPAL
# ------------------------------------------------------------

if __name__ == '__main__':
    """
    Ejecuta la aplicación Flask en modo desarrollo (debug),
    permitiendo ver cambios en tiempo real.
    """
    app.run(debug=True)
