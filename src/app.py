# '/api/v1/info'
# '/api/v1/healths'

from flask import Flask, jsonify
import datetime
import socket

app = Flask(__name__)

@app.route("/api/v1/info")
def details():
    return jsonify({
        'time': datetime.datetime.now(),
        'hostname': socket.gethostname(),
        'message': 'You are doing great, Human!',
        'deployed_on': 'k8s'
    })

@app.route('/api/v1/healths')
def health():
    return jsonify({
        'status': 'up'
    }), 200

if __name__ == '__main__':
    app.run(host="0.0.0.0")

