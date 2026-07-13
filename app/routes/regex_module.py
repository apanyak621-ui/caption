from flask import Blueprint, render_template, request, jsonify

regex_bp = Blueprint("regex", __name__, template_folder="../templates")


@regex_bp.route("/", methods=["GET"])
def index():
    return render_template("regex.html")


@regex_bp.route("/convert", methods=["POST"])
def convert_re_to_nfa():
    """
    Terima Regular Expression, konversi ke NFA (Thompson's construction),
    lalu ke DFA, dan tampilkan grammar reguler yang setara.

    Payload: {"regex": "(a|b)*abb"}
    """
    data = request.get_json()
    regex = data.get("regex", "") if data else ""

    # TODO: parsing regex -> NFA (Thompson construction)
    # TODO: konversi NFA -> DFA
    # TODO: generate aturan produksi grammar reguler setara

    return jsonify({
        "regex": regex,
        "nfa": {},
        "dfa": {},
        "grammar_rules": []
    })


@regex_bp.route("/match", methods=["POST"])
def match_string():
    """Uji apakah string cocok dengan pola RE (via DFA yang dihasilkan)."""
    data = request.get_json()
    # TODO: jalankan string di DFA hasil konversi regex
    return jsonify({"matched": False})
