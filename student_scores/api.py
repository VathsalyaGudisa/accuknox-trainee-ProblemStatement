
from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"name": "Ananya", "score": 85},
    {"name": "Rahul", "score": 72},
    {"name": "Priya", "score": 91},
    {"name": "Arjun", "score": 68},
    {"name": "Sneha", "score": 95}
]


@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
