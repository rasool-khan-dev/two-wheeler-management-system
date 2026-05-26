import os
from flask import Flask
from routes.auth_routes import auth_bp
from routes.admin_routes import admin_bp
from routes.mechanic_routes import mechanic_bp

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "fallback_dev_key")

app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(mechanic_bp)

if __name__ == "__main__":
    app.run(debug=False)