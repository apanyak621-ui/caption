from flask import Blueprint, render_template, request, jsonify

chomsky_bp = Blueprint("chomsky", __name__, template_folder="../templates")


@chomsky_bp.route("/", methods=["GET"])
def index():
    return render_template("chomsky.html")


@chomsky_bp.route("/classify", methods=["POST"])
def classify_grammar():
    """Klasifikasikan grammar ke Tipe 0-3 berdasarkan aturan produksi."""
    data = request.get_json()
    # TODO: cek aturan produksi ruas kiri/kanan sesuai definisi tiap tipe
    return jsonify({"type": None, "reasoning": []})


@chomsky_bp.route("/to-cnf", methods=["POST"])
def convert_to_cnf():
    """
    Konversi CFG sembarang ke Chomsky Normal Form (CNF).
    Tampilkan setiap langkah transformasi.

    Payload: {"productions": {"S": ["ASB", "a"]}, "start_symbol": "S"}
    """
    data = request.get_json()

    steps = []
    # TODO step 1: tambah start symbol baru jika S muncul di ruas kanan
    # TODO step 2: eliminasi nullable production (A -> epsilon)
    # TODO step 3: eliminasi unit production (A -> B)
    # TODO step 4: eliminasi symbol yang tidak dapat dicapai/tidak produktif
    # TODO step 5: konversi ke bentuk CNF (A -> BC atau A -> a)

    return jsonify({
        "steps": steps,
        "cnf_productions": {}
    })


@chomsky_bp.route("/to-gnf", methods=["POST"])
def convert_to_gnf():
    """Bonus: konversi CFG ke Greibach Normal Form (GNF)."""
    data = request.get_json()
    # TODO: implementasi konversi ke GNF
    return jsonify({"steps": [], "gnf_productions": {}})
