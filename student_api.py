from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"name": "Rahul", "score": 80},
    {"name": "Asha", "score": 90},
    {"name": "Sara", "score": 85},
    {"name": "Ravi", "score": 65},
    {"name": "XYZ", "score": 75}
]

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

if __name__ == "__main__":
    app.run(port=5000, debug=False)
