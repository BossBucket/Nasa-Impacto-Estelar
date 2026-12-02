import importlib.util
import os
from pathlib import Path

from dotenv import load_dotenv
from flask import (
    Flask,
    jsonify,
    redirect,
    render_template,
    request,
    send_from_directory,
    url_for,
)
from flask_cors import CORS

from Controllers import calculos

app = Flask(__name__, static_folder="Static", template_folder="templates/HTML")
CORS(app)

base = Path(__file__).parent
VISUALIZATION_DIR = base.parent / "Visualizacion"
dotenv_path = base / '.env'
load_dotenv(dotenv_path=str(dotenv_path))
app.config['GEMINI_API_KEY'] = os.getenv('GEMINI_API_KEY')
app.config['GEMINI_MODEL'] = os.getenv('GEMINI_MODEL', 'gemini-3.5-flash-lite')
app.config['ELEVENLABS_API_KEY'] = os.getenv('ELEVENLABS_API_KEY')
app.config['ELEVENLABS_VOICE_ID'] = os.getenv('ELEVENLABS_VOICE_ID', 'pqHfZKP75CvOlQylNhV4')
if app.config.get('GEMINI_API_KEY'):
    print('GEMINI_API_KEY loaded')
else:
    print('GEMINI_API_KEY not found in .env or environment')

def _register_api_blueprint(app):
    try:
        from app.routes import bp as api_bp
        app.register_blueprint(api_bp)
        return True
    except Exception as exc:  # noqa: BLE001 - try several import strategies
        app.logger.debug('Could not register API blueprint: %s', exc)
    try:
        from routes import bp as api_bp
        app.register_blueprint(api_bp)
        return True
    except Exception as exc:  # noqa: BLE001 - try several import strategies
        app.logger.debug('Could not register API blueprint: %s', exc)
    try:
        base = Path(__file__).parent
        routes_path = base / 'routes.py'
        if routes_path.exists():
            spec = importlib.util.spec_from_file_location('app.routes', str(routes_path))
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            if hasattr(module, 'bp'):
                app.register_blueprint(module.bp)
                return True
    except Exception as exc:  # noqa: BLE001 - try several import strategies
        app.logger.debug('Could not register API blueprint: %s', exc)
    return False


# Attempt to register the API blueprint from different possible locations so
# endpoints under /api (e.g. /api/simulate) are available regardless of how the
# app is started.
if not _register_api_blueprint(app):
    print('Warning: api blueprint not registered (no app.routes or routes.py found)')



@app.route("/")
def home():
    return render_template("index.html")

@app.route("/visualizacion/")
def visualizacion_index():
    return send_from_directory(VISUALIZATION_DIR, "index.html")

@app.route("/visualizacion/<path:filename>")
def visualizacion(filename):
    return send_from_directory(VISUALIZATION_DIR, filename)

@app.route("/simulacion")
def simulacion():
    return redirect(url_for("visualizacion", filename="3denv.html"))

@app.route("/meteoritos")
def meteoritos():
    return render_template("meteoritos.html")

@app.route("/index")
def index():
    return render_template("index.html")

@app.route("/fuentes")
def fuerntes():
    return render_template("fuentes.html")
    

@app.route("/lista", methods=["GET"])
def lista_meteoros():
    names = calculos.Listameteoros()
    if names:
        return jsonify(names)
    return jsonify({"error": "No encontrado"})

@app.route("/infoasteroide", methods=["GET"])
def info_asteroide():#no pasar parametro ya esta en si en la peticion
    name = request.args.get("name")
    info = calculos.infoasteroide(name)
    if info:
        return jsonify(info)
    return jsonify({"error": "No encontrado"}), 404

@app.route("/velocidad", methods=["GET"])
def velocidad():
    name = request.args.get("name")
    info = calculos.velocidad(name)
    if info:
        return jsonify(info)
    return jsonify({"error": "No encontrado"}), 404

@app.route("/todos", methods=["GET"])
def todos():
    name = request.args.get("name")
    if not name:
        return jsonify({"error": "Falta el parámetro 'name'"}), 400
    info = calculos.todos(name)
    if info:
        impact_stats = info.get("impact_stats", {})
        return jsonify({
            "nombreElemento": info.get("name", "N/A"),
            "velocidad": info.get("velocity", "N/A"),
            "tamano": info.get("diameter_meters", "N/A"),
            "orbita": info.get("orbit_radius_au", "N/A"),
            "scale_category": impact_stats.get("scale_category", "N/A"),
            "energy_megatons": impact_stats.get("energy_megatons", "N/A"),
            
        })
    return jsonify({"error": "No encontrado"}), 404



@app.route("/lista_mayor_impacto", methods=["GET"])
def lista_mayor_impacto():
    top5 = calculos.top_impacto(5)
    return jsonify(top5)

if __name__ == "__main__":
    debug = os.getenv("FLASK_DEBUG", "false").lower() in ("1", "true", "yes")
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "5000"))
    app.run(host=host, port=port, debug=debug)
