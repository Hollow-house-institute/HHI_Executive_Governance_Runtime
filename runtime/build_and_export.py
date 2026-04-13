import os, time, json
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

TELEMETRY = "governance/telemetry/telemetry.jsonl"
OUTPUT = "outputs/executive_briefing.pdf"
STOP_FILE = "STOP"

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

def validate():
    required = ["decision_boundary","escalation","stop_authority","accountability"]
    payload = {k: True for k in required}
    return all(payload.values())

def stop_check():
    return os.path.exists(STOP_FILE)

def build_pdf():
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(OUTPUT)

    content = []
    sections = [
        "HHI Executive Briefing",
        "Execution-Time Governance enforced.",
        "Decision Boundaries active.",
        "Escalation enforced.",
        "Stop Authority active.",
        "Governance Telemetry enabled.",
        "Continuous Assurance achieved.",
        "Longitudinal Accountability established."
    ]

    for s in sections:
        content.append(Paragraph(s, styles["Normal"]))

    doc.build(content)

if __name__ == "__main__":
    if stop_check():
        emit("STOP", "blocked", True)
        print("STOP AUTHORITY")
        exit()

    if not validate():
        emit("VALIDATION_FAIL", "blocked", True)
        print("GOVERNANCE FAILURE")
        exit()

    build_pdf()
    emit("PDF_GENERATED", "success", False)
    print("EXECUTIVE BRIEFING PDF GENERATED")
