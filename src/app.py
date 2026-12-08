# '/api/v1/details'
# '/api/v1/healths'

from flask import Flask, jsonify
import datetime
import socket

app = Flask(__name__)

@app.route("/api/v1/details")
def details():
    return jsonify({
        'time': datetime.datetime.now(),
        'hostname': socket.gethostname(),
        'message': 'You are doing great, Human!'
    })

@app.route('/api/v1/healths')
def health():
    return jsonify({
        'status': 'up'
    }), 200

if __name__ == '__main__':
    app.run(host="0.0.0.0")

