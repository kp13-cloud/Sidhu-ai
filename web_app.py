import http.server
import socketserver
import json
import urllib.parse
import os

PORT = 8080

HTML_PAGE = """<!DOCTYPE html>
<html>
<head>
    <title>Sidhu AI Assistant</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { background: #0f172a; color: #e2e8f0; font-family: monospace; margin: 0; padding: 20px; }
        h2 { color: #38bdf8; text-align: center; }
        #chat { max-width: 600px; margin: 0 auto; background: #1e293b; padding: 15px; border-radius: 8px; height: 60vh; overflow-y: auto; border: 1px solid #334155; }
        .msg { margin-bottom: 12px; line-height: 1.4; }
        .user { color: #38bdf8; }
        .ai { color: #4ade80; }
        #form { max-width: 600px; margin: 15px auto; display: flex; gap: 10px; }
        input { flex: 1; padding: 12px; background: #0f172a; border: 1px solid #475569; color: white; border-radius: 6px; font-size: 16px; }
        button { padding: 12px 20px; background: #2563eb; color: white; border: none; border-radius: 6px; cursor: pointer; font-weight: bold; }
        button:hover { background: #1d4ed8; }
    </style>
</head>
<body>
    <h2>Sidhu AI Terminal App</h2>
    <div id="chat">
        <div class="msg ai"><b>Sidhu AI:</b> Salam! Main Sidhu AI hoon. Aapka personal terminal assistant. Yahan apna message type karein:</div>
    </div>
    <div id="form">
        <input type="text" id="prompt" placeholder="Type prompt..." autofocus autocomplete="off">
        <button onclick="sendMsg()">Send</button>
    </div>
    <script>
        const chat = document.getElementById('chat');
        const promptInput = document.getElementById('prompt');
        
        promptInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') sendMsg();
        });

        async function sendMsg() {
            const text = promptInput.value.trim();
            if(!text) return;
            
            chat.innerHTML += `<div class="msg user"><b>You:</b> ${text}</div>`;
            promptInput.value = '';
            chat.scrollTop = chat.scrollHeight;
            
            try {
                const res = await fetch('/api?q=' + encodeURIComponent(text));
                const data = await res.json();
                chat.innerHTML += `<div class="msg ai"><b>Sidhu AI:</b> ${data.reply}</div>`;
            } catch(e) {
                chat.innerHTML += `<div class="msg ai"><b>Sidhu AI:</b> Error connecting to backend.</div>`;
            }
            chat.scrollTop = chat.scrollHeight;
        }
    </script>
</body>
</html>
"""

class SidhuHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        if parsed_path.path == '/':
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(HTML_PAGE.encode('utf-8'))
        elif parsed_path.path == '/api':
            query = urllib.parse.parse_qs(parsed_path.query)
            q = query.get('q', [''])[0]
            
            # Generate AI response using sidhu_ai logic or mock/fallback
            reply = f"Received your prompt: '{q}'. Sidhu AI core is active and operational!"
            try:
                # Try importing sidhu_ai if available
                import sidhu_ai
                reply = f"Sidhu AI Processed: {q} (API Key loaded: {bool(os.environ.get('GEMINI_API_KEY'))})"
            except Exception as e:
                pass
                
            response_data = {"reply": reply}
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response_data).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == '__main__':
    with socketserver.TCPServer(("", PORT), SidhuHandler) as httpd:
        print(f"Sidhu AI Web App running at http://localhost:{PORT}")
        httpd.serve_forever()
