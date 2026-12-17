import os
DB_PATH = os.environ.get("DATABASE_PATH", "tasks.db")
from flask import Flask, request, redirect, render_template_string, url_for
import sqlite3

app = Flask(__name__)

# Database initialization
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Complete Dashboard HTML
HTML = """
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Student Task Manager</title>

    <link rel="stylesheet"
    href="{{ url_for('static', filename='style.css') }}">
</head>

<body>

    <header class="topbar">
        <div class="brand">
            <span class="brand-icon">S.</span>
            <span>STUDENT TASK MANAGER</span>
        </div>

        <div class="topbar-right">
            <span class="status-dot"></span>
            <span class="status-text">Local Workspace</span>
        </div>
    </header>

    <main class="container">

        <section class="intro">
            <div>
                <p class="eyebrow">YOUR ACADEMIC WORKSPACE</p>
                <h1>Stay focused.<br><span>Get things done.</span></h1>
                <p class="intro-text">
                    Organize your academic activities and keep track
                    of the tasks that matter.
                </p>
            </div>

            <div class="date-card">
                <span class="date-label">WORKSPACE</span>
                <strong>My Dashboard</strong>
                <span class="date-subtitle">Student Productivity</span>
            </div>
        </section>

        <section class="overview">

            <div class="overview-heading">
                <h2>Overview</h2>
                <span>YOUR TASK SUMMARY</span>
            </div>

            <div class="stats-grid">

                <div class="stat-card total-card">
                    <div class="stat-top">
                        <span>Total tasks</span>
                        <span class="stat-symbol">01</span>
                    </div>

                    <h3>{{ tasks|length }}</h3>
                    <p>Tasks in your workspace</p>
                </div>

                <div class="stat-card database-card">
                    <div class="stat-top">
                        <span>Storage</span>
                        <span class="storage-icon">↗</span>
                    </div>

                    <h3>SQLite</h3>
                    <p>Your tasks are saved locally</p>
                    <a href="{{ url_for('view_database') }}">
                        View Database →
                    </a>
                </div>

            </div>
        </section>

        <section class="task-section">

            <div class="section-heading">
                <div>
                    <p class="eyebrow">PLAN YOUR DAY</p>
                    <h2>Manage your tasks</h2>
                </div>

                <span class="task-count">
                    {{ tasks|length }} TASKS
                </span>
            </div>

            <div class="add-card">

                <div class="add-heading">
                    <div class="add-icon">+</div>

                    <div>
                        <h3>Add a new task</h3>
                        <p>What would you like to accomplish?</p>
                    </div>
                </div>

                <form action="/add" method="POST" class="add-form">

                    <input
                        type="text"
                        name="task"
                        placeholder="Enter your academic task..."
                        maxlength="200"
                        required
                    >

                    <button type="submit" class="add-button">
                        Add task <span>→</span>
                    </button>

                </form>

            </div>

            <div class="list-heading">
                <h3>Your task list</h3>
                <span>Manage your activities below</span>
            </div>

            <div class="task-list">

                {% for task in tasks %}

                    <div class="task-item">

                        <div class="task-info">
                            <span class="task-number">
                                {{ "%02d"|format(loop.index) }}
                            </span>

                            <span class="task-name">
                                {{ task[1] }}
                            </span>
                        </div>

                        <div class="task-actions">

                            <form
                                action="/edit/{{ task[0] }}"
                                method="POST"
                                class="edit-form"
                            >
                                <input
                                    type="text"
                                    name="updated_task"
                                    value="{{ task[1] }}"
                                    maxlength="200"
                                    required
                                >

                                <button type="submit" class="edit-button">
                                    Edit / Save
                                </button>
                            </form>

                            <form
                                action="/delete/{{ task[0] }}"
                                method="POST"
                                onsubmit="return confirm('Are you sure you want to delete this task?');"
                            >
                                <button type="submit" class="delete-button">
                                    Delete
                                </button>
                            </form>

                        </div>
                    </div>

                {% else %}

                    <div class="empty-state">
                        <div class="empty-icon">✓</div>
                        <h3>No tasks yet</h3>
                        <p>Add your first academic task to get started.</p>
                    </div>

                {% endfor %}

            </div>

        </section>

        <footer>
            <span>STUDENT TASK MANAGEMENT SYSTEM</span>
            <span>Built with Python · Flask · SQLite</span>
        </footer>

    </main>

</body>
</html>
"""


# Database Records HTML
DATABASE_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Database Records | Student Task Manager</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            padding: 40px 20px;
            font-family: Arial, sans-serif;
            background: #f6f1e8;
            color: #322c63;
        }

        .database-container {
            max-width: 900px;
            margin: auto;
        }

        .database-card {
            background: white;
            padding: 30px;
            border-radius: 16px;
            box-shadow: 0 8px 30px rgba(50, 44, 99, 0.08);
        }

        h1 {
            margin-top: 0;
        }

        .subtitle {
            color: #777;
            margin-bottom: 25px;
        }

        .database-info {
            background: #eee9fa;
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 25px;
            line-height: 1.8;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            text-align: left;
        }

        th, td {
            padding: 15px;
            border-bottom: 1px solid #eee;
        }

        th {
            background: #322c63;
            color: white;
        }

        tr:hover {
            background: #f8f6fc;
        }

        .back-button {
            display: inline-block;
            margin-top: 25px;
            padding: 12px 20px;
            background: #6555a3;
            color: white;
            text-decoration: none;
            border-radius: 8px;
        }

        .empty {
            padding: 25px;
            background: #f8f6fc;
            border-radius: 10px;
            color: #777;
        }
    </style>
</head>

<body>

    <main class="database-container">

        <div class="database-card">

            <h1>SQLite Database Records</h1>

            <p class="subtitle">
                Student Task Management System
            </p>

            <div class="database-info">
                <strong>Database:</strong> tasks.db<br>
                <strong>Table:</strong> tasks<br>
                <strong>Total Records:</strong> {{ records|length }}<br>
                <strong>Connection:</strong> Connected
            </div>

            <h2>Stored Task Records</h2>

            {% if records %}

                <table>
                    <thead>
                        <tr>
                            <th>Task ID</th>
                            <th>Task Name</th>
                        </tr>
                    </thead>

                    <tbody>
                        {% for record in records %}
                            <tr>
                                <td>{{ record[0] }}</td>
                                <td>{{ record[1] }}</td>
                            </tr>
                        {% endfor %}
                    </tbody>
                </table>

            {% else %}

                <div class="empty">
                    No records found. Add a task from your dashboard.
                </div>

            {% endif %}

            <a href="{{ url_for('home') }}" class="back-button">
                ← Back to Dashboard
            </a>

        </div>

    </main>

</body>
</html>
"""


# Display tasks on dashboard
@app.route("/")
def home():

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    tasks = cursor.fetchall()

    conn.close()

    return render_template_string(HTML, tasks=tasks)


# View actual SQLite database records
@app.route("/database")
def view_database():

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks ORDER BY id ASC")
    records = cursor.fetchall()

    conn.close()

    return render_template_string(
        DATABASE_HTML,
        records=records
    )


# Add task
@app.route("/add", methods=["POST"])
def add_task():

    task = request.form.get("task", "").strip()

    if task:
        conn = sqlite3.connect("tasks.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO tasks (task) VALUES (?)",
            (task,)
        )

        conn.commit()
        conn.close()

    return redirect(url_for("home"))


# Edit task
@app.route("/edit/<int:task_id>", methods=["POST"])
def edit_task(task_id):

    updated_task = request.form.get("updated_task", "").strip()

    if updated_task:
        conn = sqlite3.connect("tasks.db")
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE tasks SET task = ? WHERE id = ?",
            (updated_task, task_id)
        )

        conn.commit()
        conn.close()

    return redirect(url_for("home"))


# Delete task
@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))



# Run application
if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=False)
