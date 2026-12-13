from flask import Flask, render_template_string, request, jsonify
import json
from datetime import datetime
import os

app = Flask(__name__)

# File to store visitor location logs
LOG_FILE = "location_logs.json"

def load_logs():
    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, "r") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_logs(logs):
    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)

INDEX_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Location Sharing Demo</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: #0f172a;
            color: #e2e8f0;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .card {
            background: #1e293b;
            padding: 2rem;
            border-radius: 12px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.3);
            text-align: center;
            max-width: 400px;
            width: 100%;
        }
        h2 { margin-bottom: 0.5rem; color: #38bdf8; }
        p { color: #94a3b8; font-size: 0.95rem; margin-bottom: 1.5rem; }
        button {
            background: #3b82f6;
            color: white;
            border: none;
            padding: 0.75rem 1.5rem;
            font-size: 1rem;
            border-radius: 8px;
            cursor: pointer;
            transition: background 0.2s;
        }
        button:hover { background: #2563eb; }
        #status { margin-top: 1rem; font-size: 0.9rem; color: #34d399; }
    </style>
</head>
<body>
    <div class="card">
        <h2>Location Sharing Portal</h2>
        <p>Click below to share your current location for demonstration purposes.</p>
        <button id="shareBtn" onclick="getLocation()">Share Location</button>
        <div id="status"></div>
    </div>

    <script>
        function getLocation() {
            const status = document.getElementById("status");
            if (!navigator.geolocation) {
                status.innerText = "Geolocation is not supported by your browser";
                status.style.color = "#f87171";
                return;
            }

            status.innerText = "Requesting location permission...";
            
            navigator.geolocation.getCurrentPosition(
                (position) => {
                    const lat = position.coords.latitude;
                    const lon = position.coords.longitude;
                    const accuracy = position.coords.accuracy;

                    status.innerText = `Location acquired! Sending to server...`;

                    fetch('/update_location', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ lat: lat, lon: lon, accuracy: accuracy })
                    })
                    .then(res => res.json())
                    .then(data => {
                        status.innerText = "Location successfully logged!";
                    })
                    .catch(err => {
                        status.innerText = "Failed to send location to server.";
                        status.style.color = "#f87171";
                    });
                },
                (error) => {
                    status.innerText = "Permission denied or unavailable: " + error.message;
                    status.style.color = "#f87171";
                },
                { enableHighAccuracy: true, timeout: 10000, maximumAge: 0 }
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
    <title>Location Dashboard</title>
    <style>
        body {
            font-family: sans-serif;
            background: #0f172a;
            color: #e2e8f0;
            padding: 2rem;
            margin: 0;
        }
        h1 { color: #38bdf8; }
        table {
            width: 100%;
            border-collapse: collapse;
            background: #1e293b;
            border-radius: 8px;
            overflow: hidden;
            margin-top: 1rem;
        }
        th, td {
            padding: 12px 16px;
            text-align: left;
            border-bottom: 1px solid #334155;
        }
        th { background: #334155; color: #f8fafc; }
        tr:hover { background: #273548; }
        a { color: #38bdf8; text-decoration: none; }
        a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <h1>Collected Locations Dashboard</h1>
    <p><a href="/">← Back to Home</a></p>
    <table>
        <thead>
            <tr>
                <th>Time</th>
                <th>IP Address</th>
                <th>Latitude</th>
                <th>Longitude</th>
                <th>Accuracy (m)</th>
                <th>Map Link</th>
            </tr>
        </thead>
        <tbody>
            {% for log in logs %}
            <tr>
                <td>{{ log.time }}</td>
                <td>{{ log.ip }}</td>
                <td>{{ log.lat }}</td>
                <td>{{ log.lon }}</td>
                <td>{{ log.accuracy }}</td>
                <td><a href="https://www.openstreetmap.org/?mlat={{ log.lat }}&mlon={{ log.lon }}#map=16/{{ log.lat }}/{{ log.lon }}" target="_blank">View Map</a></td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(INDEX_HTML)

@app.route('/update_location', methods=['POST'])
def update_location():
    data = request.get_json()
    if not data or 'lat' not in data or 'lon' not in data:
        return jsonify({"error": "Invalid data"}), 400

    log_entry = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "ip": request.headers.Printf if hasattr(request.headers, 'Printf') else request.remote_addr,
        "lat": data['lat'],
        "lon": data['lon'],
        "accuracy": data.get('accuracy', 'N/A')
    }

    logs = load_logs()
    logs.insert(0, log_entry)  # newest first
    save_logs(logs)

    return jsonify({"status": "success", "message": "Location logged"})

@app.route('/dashboard')
def dashboard():
    logs = load_logs()
    return render_template_string(DASHBOARD_HTML, logs=logs)

if __name__ == '__main__':
    print("[+] Starting Geolocation Web App on http://0.0.0.0:5000")
    print("[+] View dashboard at http://localhost:5000/dashboard")
    app.run(host='0.0.0.0', port=5000, debug=False)
