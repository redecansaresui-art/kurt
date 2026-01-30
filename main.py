from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")



@app.route("/")
def landing():
    return render_template("landing.html")

@app.route("/api/sensor-data", methods=["POST"])
def receive_data():
    data = {
        "temperature": 26.5,
        "humidity": 60.2
    }

    socketio.emit("sensor_update", data)
    return {"status": "ok"}

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)
