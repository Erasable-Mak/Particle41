from flask import Flask, request, jsonify
from datetime import datetime
import socket

app = Flask(__name__)

@app.route('/')
def get_time():
    timestamp = datetime.now().isoformat()

    client_ip = request.remote_addr

    hostname = socket.gethostname()
    server_ip = socket.gethostbyname(hostname)
    
    return jsonify({
        "timestamp": timestamp,
        "ip": client_ip,
        "server_hostname": hostname,
        "server_ip": server_ip
    })

if __name__ == '__main__':
    # binding to 0.0.0.0 to make it accessible from outside the container
    app.run(host='0.0.0.0', port=5000, debug=False)
