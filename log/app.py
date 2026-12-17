from datetime import datetime, timezone

from flask import Flask, jsonify, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest

app = Flask(__name__)

# Licznik prób z jedną etykietą: found = "true" / "false".
# Bez hash_prefix w etykiecie - to byłyby dane o sprawdzanych hasłach
# i osobny szereg czasowy dla każdego prefiksu w Prometheusie.
ATTEMPTS = Counter("log_attempts", "Liczba zarejestrowanych prób sprawdzenia skrótu", ["found"])

@app.post("/log")
def log_attempt():
    data = request.get_json(silent=True) or {}
    # Tylko metadane próby - usługa log nie dostaje pełnego skrótu, hasła ani dostępu do bazy
    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "hash_prefix": str(data.get("hash_prefix", ""))[:5],
        "found": bool(data.get("found")),
    }
    print(f"log: {entry}", flush=True)
    ATTEMPTS.labels(found="true" if entry["found"] else "false").inc()
    return jsonify({"status": "logged"}), 201

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

@app.get("/metrics")
def metrics():
    # Format tekstowy Prometheusa - odczytuje go Prometheus w sieci Compose (log nie ma portu na hoście)
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}
