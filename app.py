from flask import Flask
from routes.auth_routes import auth_bp
from routes.admin_routes import admin_bp
from routes.mechanic_routes import mechanic_bp
#from routes.admin_routes import admin_bp
#from routes.service_routes import service_bp

app = Flask(__name__)

#secret key for sessions
app.secret_key="two_wheeler_secret_key"

#register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(mechanic_bp)
# app.register_blueprint(admin_bp)
# app.register_blueprint(service_bp)

if __name__=="__main__":
    app.run(debug=True)