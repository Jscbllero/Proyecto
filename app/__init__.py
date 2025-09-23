from flask import Flask

def create_app():
    app = Flask(__name__)

    # Config básica (ej: clave secreta para formularios)
    app.config['SECRET_KEY'] = 'supersecretkey'

    # Registrar rutas
    from .routes import main
    app.register_blueprint(main)

    return app
