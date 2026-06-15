
from flask import Flask, jsonify, request

app = Flask(__name__)


class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1

    def add_task(self, title):
        if not title or not isinstance(title, str):
            raise ValueError("Task title must be a non-empty string.")

        task = {
            "id": self.next_id,
            "title": title.strip(),
            "completed": False,
        }

        self.tasks[self.next_id] = task
        self.next_id += 1

        return task

    def remove_task(self, task_id):
        if task_id not in self.tasks:
            raise KeyError(f"Task {task_id} not found.")

        return self.tasks.pop(task_id)

    def complete_task(self, task_id):
        if task_id not in self.tasks:
            raise KeyError(f"Task {task_id} not found.")

        self.tasks[task_id]["completed"] = True
        return self.tasks[task_id]

    def list_pending_tasks(self):
        return [
            task
            for task in self.tasks.values()
            if not task["completed"]
        ]


task_manager = TaskManager()


@app.route("/tasks", methods=["POST"])
def create_task():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "Request body is required"}), 400

        task = task_manager.add_task(data.get("title"))

        return jsonify(task), 201

    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/tasks/pending", methods=["GET"])
def get_pending_tasks():
    return jsonify(task_manager.list_pending_tasks()), 200


@app.route("/tasks/<int:task_id>/complete", methods=["PUT"])
def complete_task(task_id):
    try:
        task = task_manager.complete_task(task_id)
        return jsonify(task), 200

    except KeyError as e:
        return jsonify({"error": str(e)}), 404


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    try:
        task_manager.remove_task(task_id)

        return jsonify({
            "message": f"Task {task_id} removed successfully"
        }), 200

    except KeyError as e:
        return jsonify({"error": str(e)}), 404


@app.errorhandler(Exception)
def handle_unexpected_error(error):
    return jsonify({
        "error": "Internal server error",
        "details": str(error)
    }), 500


if __name__ == "__main__":
    app.run(debug=True)

