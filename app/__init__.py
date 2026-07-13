from flask import Flask, render_template


def create_app():
    app = Flask(__name__)
    app.config["JSON_SORT_KEYS"] = False

    # Registrasi blueprint per modul
    from app.routes.fsa import fsa_bp
    from app.routes.regex_module import regex_bp
    from app.routes.pda_cfg import pda_cfg_bp
    from app.routes.chomsky import chomsky_bp

    app.register_blueprint(fsa_bp, url_prefix="/fsa")
    app.register_blueprint(regex_bp, url_prefix="/regex")
    app.register_blueprint(pda_cfg_bp, url_prefix="/pda-cfg")
    app.register_blueprint(chomsky_bp, url_prefix="/chomsky")

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.errorhandler(404)
    def not_found(e):
        return render_template("404.html"), 404

    return app
