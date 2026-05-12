# -----------------------------------------------
# Archivo principal de la API
# Aqui se arranca el servidor y se registran
# todas las rutas (blueprints) de los controllers
# -----------------------------------------------

from flask import Flask, jsonify
from flask_jwt_extended import JWTManager
from config import JWT_SECRET

# Importar los blueprints de cada controller
from controllers.usuario_controller import usuario_bp
from controllers.auth_controller import auth_bp
from controllers.producto_controller import producto_bp
from controllers.venta_controller import venta_bp

# Crear la aplicacion de Flask
app = Flask(__name__)

# Configurar JWT (flask-jwt-extended)
app.config["JWT_SECRET_KEY"] = JWT_SECRET
jwt = JWTManager(app)

# Configurar flask-mysqldb
app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = "202113cap"
app.config["MYSQL_DB"] = "DBPUNTOVENTA"

# Registrar los blueprints (las rutas de cada modulo)
app.register_blueprint(usuario_bp, url_prefix="/api/usuarios")
app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(producto_bp, url_prefix="/api/productos")
app.register_blueprint(venta_bp, url_prefix="/api/ventas")


# Ruta de inicio para verificar que la API esta funcionando
@app.route("/")
def inicio():
    return jsonify({"mensaje": "API Punto de Venta funcionando correctamente"}), 200


# Arrancar el servidor
if __name__ == "__main__":
    print("=" * 50)
    print("  API PUNTO DE VENTA")
    print("  Servidor corriendo en http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)