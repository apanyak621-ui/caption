from flask import Blueprint, render_template, request, jsonify

pda_cfg_bp = Blueprint("pda_cfg", __name__, template_folder="../templates")


@pda_cfg_bp.route("/", methods=["GET"])
def index():
    return render_template("pda_cfg.html")


@pda_cfg_bp.route("/derive", methods=["POST"])
def derive():
    """
    Terima CFG (aturan produksi) + string, hasilkan derivasi
    (leftmost/rightmost) dan pohon penurunan (parse tree).

    Payload contoh:
    {
        "productions": {"S": ["aSb", "ab"]},
        "start_symbol": "S",
        "input_string": "aabb",
        "derivation_type": "leftmost"
    }
    """
    data = request.get_json()

    # TODO: implementasi simulasi PDA berdasarkan CFG (via konversi CFG->PDA)
    # TODO: implementasi derivasi leftmost/rightmost
    # TODO: implementasi pembangunan parse tree (struktur node untuk divisualisasikan)

    return jsonify({
        "accepted": False,
        "derivation_steps": [],
        "parse_tree": None
    })
