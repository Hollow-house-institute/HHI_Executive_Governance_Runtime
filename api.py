from flask import Flask, jsonify
import os, time, json

app = Flask(__name__)

STOP_FILE = "STOP"
STATE_FILE = "governance/state.json"
TELEMETRY = "governance/telemetry/telemetry.jsonl"

def load_state():
    if not os.path.exists(STATE_FILE):
        return {"drift": 0}
    with open(STATE_FILE) as f:
        return json.load(f)

def save_state(state):
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def stop_check():
    return os.path.exists(STOP_FILE)

def emit(event, outcome, escalation):
    entry = {
        "event": event,
        "outcome": outcome,
        "escalation": escalation,
        "timestamp": time.time()
    }
    os.makedirs(os.path.dirname(TELEMETRY), exist_ok=True)
    with open(TELEMETRY, "a") as f:
        f.write(json.dumps(entry) + "\\n")

@app.route("/")
def root():
    return jsonify({"system": "HHI Governance API", "status": "active"})

@app.route("/governance")
def governance():

    if stop_check():
        emit("STOP_TRIGGERED", "blocked", True)
        return jsonify({
            "status": "STOP_AUTHORITY",
            "drift": 100,
            "escalation": True
        }), 423

    state = load_state()
    drift = state.get("drift", 0)

    escalation = drift > 50

    emit("GOVERNANCE_CHECK", "success", escalation)

    return jsonify({
        "status": "NORMAL",
        "decision_boundary": "ENFORCED",
        "drift": drift,
        "escalation": escalation,
        "governance_stability_index": 100 - drift
    })

@app.route("/drift/<int:level>")
def drift(level):
    state = {"drift": level}
    save_state(state)

    escalation = level > 50

    emit("DRIFT_UPDATE", level, escalation)

    return jsonify({
        "drift": level,
        "escalation": escalation,
        "status": "UPDATED"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
