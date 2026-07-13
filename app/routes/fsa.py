from flask import Blueprint, render_template, request, jsonify

fsa_bp = Blueprint("fsa", __name__, template_folder="../templates")


@fsa_bp.route("/", methods=["GET"])
def index():
    return render_template("fsa.html")


@fsa_bp.route("/simulate", methods=["POST"])
def simulate():
    """
    Terima definisi mesin (Q, sigma, delta, q0, F) + string input.
    Kembalikan: accepted/rejected + trace transisi.

    Contoh payload JSON:
    {
        "states": ["q0", "q1", "q2"],
        "alphabet": ["a", "b"],
        "transitions": {"q0,a": "q1", "q1,b": "q2"},
        "start": "q0",
        "final": ["q2"],
        "input_string": "ab",
        "type": "DFA"  // atau "NFA"
    }
    """
    data = request.get_json()

    # TODO: implementasi simulasi DFA/NFA
    # TODO: implementasi konversi NFA -> DFA
    # TODO: implementasi Moore Machine (output per state)
    # TODO: implementasi Mealy Machine (output per transisi)

    trace = []
    accepted = False

    return jsonify({
        "accepted": accepted,
        "trace": trace,
        "input": data.get("input_string", "") if data else ""
    })


@fsa_bp.route("/convert-nfa-dfa", methods=["POST"])
def convert_nfa_to_dfa():
    """Konversi NFA -> DFA menggunakan subset construction."""
    data = request.get_json()
    # TODO: implementasi subset construction
    return jsonify({"dfa": {}})
