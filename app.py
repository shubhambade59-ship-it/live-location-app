from flask import Flask, render_template_string, request
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
    <h2>IP Information</h2>
    <p>This page processes your public IP to show approximate network information.</p>
    <pre id="result">Loading...</pre>
    <script>
    fetch('/my-ip')
    .then(r => r.json())
    .then(d => document.getElementById('result').textContent =
      'IP: '+d.ip+'\\nCity: '+(d.city||'Unavailable')+
      '\\nState: '+(d.region||'Unavailable')+
      '\\nCountry: '+(d.country||'Unavailable')+
      '\\nISP: '+(d.isp||'Unavailable'))
    .catch(() => document.getElementById('result').textContent =
      'Information unavailable');
    </script>
    """)

@app.route("/my-ip")
def my_ip():
    ip = request.remote_addr
    try:
        r = requests.get(f"https://ipwho.is/{ip}", timeout=10)
        d = r.json()
        if not d.get("success"):
            return {"ip": ip, "error": "Lookup unavailable"}
        return {
            "ip": ip,
            "city": d.get("city"),
            "region": d.get("region"),
            "country": d.get("country"),
            "isp": d.get("connection", {}).get("isp")
        }
    except requests.RequestException:
        return {"ip": ip, "error": "Lookup unavailable"}

if __name__ == "__main__":
    app.run()
