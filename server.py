from flask import Flask, request, jsonify
import os

app = Flask(__name__)
TRIAGE_FILE = "/home/adamofsound/kanban_triage.txt"

@app.route('/add_task', methods=['POST'])
def add_task():
    data = request.json
    task = data.get('task')
    if task:
        with open(TRIAGE_FILE, "a") as f:
            f.write(task + "\n")
        return jsonify({"status": "success"}), 200
    return jsonify({"status": "error", "message": "No task provided"}), 400

if __name__ == '__main__':
    app.run(port=5000)
