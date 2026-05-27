from flask import Flask, render_template, request, redirect, url_for, jsonify, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

# In-memory data store (replace with a database in production)
tasks = [
    {"id": 1, "title": "Buy groceries", "done": False, "created_at": "2024-01-01"},
    {"id": 2, "title": "Read a book", "done": True, "created_at": "2024-01-02"},
]
next_id = 3


# ─── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Home page – lists all tasks."""
    return render_template("index.html", tasks=tasks, now=datetime.now())


@app.route("/add", methods=["POST"])
def add_task():
    """Add a new task."""
    global next_id
    title = request.form.get("title", "").strip()
    if not title:
        flash("Task title cannot be empty!", "error")
        return redirect(url_for("index"))
    tasks.append({
        "id": next_id,
        "title": title,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d"),
    })
    next_id += 1
    flash("Task added successfully!", "success")
    return redirect(url_for("index"))


@app.route("/toggle/<int:task_id>")
def toggle_task(task_id):
    """Toggle the done/undone status of a task."""
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    """Delete a task by ID."""
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    flash("Task deleted.", "info")
    return redirect(url_for("index"))


# ─── API endpoint (bonus) ───────────────────────────────────────────────────────

@app.route("/api/tasks", methods=["GET"])
def api_tasks():
    """Return all tasks as JSON."""
    return jsonify(tasks)


@app.route("/about")
def about():
    return render_template("about.html")


# ─── Run ────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True)
