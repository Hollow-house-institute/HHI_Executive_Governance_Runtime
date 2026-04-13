import json, os

SCHEMA_KEYS = ["event","actor","decision_boundary","action","outcome","escalation","timestamp"]
FILE = "governance/telemetry/telemetry.jsonl"

def validate_line(line):
    data = json.loads(line)
    return all(k in data for k in SCHEMA_KEYS)

def validate_file():
    if not os.path.exists(FILE):
        return False

    with open(FILE) as f:
        for line in f:
            if not validate_line(line):
                return False
    return True

if __name__ == "__main__":
    if not validate_file():
        print("TELEMETRY VALIDATION FAILED")
        exit(1)
    print("TELEMETRY VALID")
