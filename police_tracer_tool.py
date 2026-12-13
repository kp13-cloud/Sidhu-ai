import os
import json
import socket
from datetime import datetime
import pyfiglet
from flask import Flask, render_template_string, request, jsonify, redirect, url_for

app = Flask(__name__)
LOG_FILE = "police_tracer_logs.json"

def load_logs():
    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, "r") as f:
                return json.load(f)
        except:
            return []
    return []

def save_logs(logs):
    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)

DISPATCH_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Emergency Dispatch & Unit Tracker</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: #090d16;
            color: #e2e8f0;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .card {
            background: #111827;
            border: 1px solid #1f2937;
            padding: 2.5rem;
            border-radius: 12px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            text-align: center;
            max-width: 420px;
            width: 100%;
        }
        .badge {
            display: inline-block;
            background: #ef4444;
            color: white;
            font-size: 0.75rem;
            font-weight: bold;
            padding: 4px 10px;
            border-radius: 4px;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 1rem;
        }
        h2 { margin-top: 0; color: #f9fafb; font-size: 1.5rem; }
        p { color: #9ca3af; font-size: 0.95rem; line-height: 1.5; margin-bottom: 1.5rem; }
        input[type="text"] {
            width: 100%;
            padding: 0.75rem;
            background: #1f2937;
            border: 1px solid #374151;
            color: white;
            border-radius: 6px;
            font-size: 0.95rem;
            box-sizing: border-box;
            margin-bottom: 1rem;
        }
        button {
            background: #2563eb;
            color: white;
            border: none;
            padding: 0.75rem 1.5rem;
            font-size: 1rem;
            font-weight: 600;
            border-radius: 6px;
            cursor: pointer;
            width: 100%;
            transition: background 0.2s;
        }
        button:hover { background: #1d4ed8; }
        #status { margin-top: 1rem; font-size: 0.9rem; color: #34d399; }
    </style>
</head>
<body>
    <div class="card">
        <div class="badge">CAD / Dispatch System</div>
        <h2>Secure Unit Check-in</h2>
        <p>Enter your assigned Unit ID or Badge Number to sync GPS telemetry with dispatch command.</p>
        <input type="text" id="unitId" placeholder="e.g. Unit-402 (Officer Smith)" />
        <button onclick="startTracing()">Connect & Share Telemetry</button>
        <div id="status"></div>
    </div>

    <script>
        function startTracing() {
            const unitId = document.getElementById("unitId").value.trim() || "Unassigned Unit";
            const status = document.getElementById("status");

            if (!navigator.geolocation) {
                status.innerText = "Error: Geolocation not supported.";
                status.style.color = "#f87171";
                return;
            }

            status.innerText = "Acquiring GPS fix...";

            // Continuous background watching or single fix
            navigator.geolocation.getCurrentPosition(
                (position) => {
                    const data = {
                        unit_id: unitId,
                        lat: position.coords.latitude,
                        lon: position.coords.longitude,
                        accuracy: position.coords.accuracy,
                        timestamp: new Date().toISOString()
                    };

                    status.innerText = "Telemetry acquired. Transmitting to CAD...";

                    fetch('/api/telemetry', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify(data)
                    })
                    .then(res => res.json())
                    .then(response => {
                        status.innerText = "Connected! Telemetry active.";
                    })
                    .catch(err => {
                        status.innerText = "Transmission failed.";
                        status.style.color = "#f87171";
                    });
                },
                (error) => {
                    status.innerText = "GPS Error: " + error.message;
                    status.style.color = "#f87171";
                },
                { enableHighAccuracy: true, timeout: 10000 }
            );
        }
    </script>
</body>
</html>
"""

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>CAD Command Dashboard - Active Traces</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: #090d16;
            color: #e2e8f0;
            padding: 2rem;
            margin: 0;
        }
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid #1f2937;
            padding-bottom: 1rem;
            margin-bottom: 2rem;
        }
        h1 { color: #f9fafb; margin: 0; font-size: 1.5rem; }
        .live-badge {
            background: #059669;
            color: white;
            padding: 4px 10px;
            border-radius: 4px;
            font-size: 0.8rem;
            font-weight: bold;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 8px;
            overflow: hidden;
        }
        th, td {
            padding: 12px 16px;
            text-align: left;
            border-bottom: 1px solid #1f2937;
            font-size: 0.9rem;
        }
        th { background: #1f2937; color: #9ca3af; text-transform: uppercase; font-size: 0.75rem; letter-spacing: 0.05em; }
        tr:hover { background: #1f293755; }
        a.map-link {
            color: #38bdf8;
            background: #0369a133;
            padding: 4px 8px;
            border-radius: 4px;
            text-decoration: none;
            border: 1px solid #0369a155;
        }
        a.map-link:hover { background: #0369a166; }
        .footer { margin-top: 2rem; color: #6b7280; font-size: 0.85rem; }
    </style>
</head>
<body>
    <div class="header">
        <h1>CAD Command Dashboard</h1>
        <span class="live-badge">SYSTEM ACTIVE</span>
    </div>

    <table>
        <thead>
            <tr>
                <th>Timestamp</th>
                <th>Unit / Identifier</th>
                <th>Latitude</th>
                <th>Longitude</th>
                <th>Accuracy</th>
                <th>IP Address</th>
                <th>Action</th>
            </tr>
        </thead>
        <tbody>
            {% if logs %}
                {% for log in logs %}
                <tr>
                    <td>{{ log.timestamp }}</td>
                    <td><strong>{{ log.unit_id }}</strong></td>
                    <td>{{ log.lat }}</td>
                    <td>{{ log.lon }}</td>
                    <td>{{ log.accuracy }}m</td>
                    <td>{{ log.ip }}</td>
                    <td>
                        <a class="map-link" href="https://maps.google.com/?q={{ log.lat }},{{ log.lon }}" target="_blank">Open Map</a>
                    </td>
                </tr>
                {% endfor %}
            {% else %}
                <tr>
                    <td colspan="7" style="text-align: center; color: #6b7280; padding: 2rem;">No telemetry feeds received yet.</td>
                </tr>
            {% endif %}
        </tbody>
    </table>

    <div class="footer">
        Auto-refresh enabled every 10 seconds.
    </div>

    <script>
        setTimeout(() => { window.location.reload(); }, 10000);
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(DISPATCH_HTML)

@app.route('/dashboard')
def dashboard():
    logs = load_logs()
    # Sort newest first
    logs.reverse()
    return render_template_string(DASHBOARD_HTML, logs=logs)

@app.route('/api/telemetry', methods=['POST'])
def telemetry():
    data = request.json
    if not data:
        return jsonify({"status": "error", "message": "No data received"}), 400

    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    
    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "unit_id": data.get("unit_id", "Unknown"),
        "lat": data.get("lat"),
        "lon": data.get("lon"),
        "accuracy": data.get("accuracy"),
        "ip": ip
    }

    logs = load_logs()
    logs.append(entry)
    save_logs(logs)

    return jsonify({"status": "success", "message": "Telemetry logged successfully"})

if __name__ == '__main__':
    banner = pyfiglet.figlet_format("POLICE CAD", font="slant")
    print(banner)
    print("=" * 60)
    print(" [+] CAD Dispatch & Unit Telemetry Tracer")
    print(" [+] Client Link        : http://127.0.0.1:5000/")
    print(" [+] Command Dashboard  : http://127.0.0.1:5000/dashboard")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=False)
