from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI()

# Fake Database (In-Memory List)
todo_db = [
    {"id": 1, "task": "Learn FastAPI fundamentals"},
    {"id": 2, "task": "Build a simple To-Do application"}
]
next_id = 3

# Helper function to generate the HTML dynamically with current tasks
def generate_html():
    tasks_html = ""
    for todo in todo_db:
        tasks_html += f"""
        <li>
            <span>{todo['task']}</span>
            <form action="/delete/{todo['id']}" method="post" style="display:inline;">
                <button type="submit" class="delete-btn">Delete</button>
            </form>
        </li>
        """
    
    # Simple HTML & CSS structure
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Simple To-Do List</title>
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #f4f6f9;
                margin: 50px auto;
                max-width: 400px;
                padding: 20px;
                background: white;
                border-radius: 8px;
                box-shadow: 0 4px 10px rgba(0,0,0,0.05);
            }}
            h2 {{ text-align: center; color: #333; }}
            .form-group {{ display: flex; gap: 10px; margin-bottom: 20px; }}
            input[type="text"] {{
                flex: 1;
                padding: 10px;
                border: 1px solid #ccc;
                border-radius: 4px;
                font-size: 16px;
            }}
            button {{
                padding: 10px 15px;
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 4px;
                cursor: pointer;
                font-weight: bold;
            }}
            button:hover {{ background-color: #0056b3; }}
            ul {{ list-style: none; padding: 0; }}
            li {{
                padding: 12px;
                background: #f9f9f9;
                border-bottom: 1px solid #eee;
                display: flex;
                justify-content: space-between;
                align-items: center;
                border-radius: 4px;
                margin-bottom: 5px;
            }}
            .delete-btn {{ background-color: #dc3545; padding: 6px 12px; font-size: 14px; }}
            .delete-btn:hover {{ background-color: #bd2130; }}
        </style>
    </head>
    <body>

        <h2>My To-Do List</h2>

        <form action="/add" method="post" class="form-group">
            <input type="text" name="task" placeholder="Add a new task..." required>
            <button type="submit">Add</button>
        </form>

        <ul>
            {tasks_html}
        </ul>

    </body>
    </html>
    """
    return html_content

# 1. GET: Render the main dashboard with existing tasks
@app.get("/", response_class=HTMLResponse)
def read_tasks():
    return generate_html()

# 2. POST: Add a new task from the form submission
@app.post("/add", response_class=HTMLResponse)
def add_task(task: str = Form(...)):
    global next_id
    todo_db.append({"id": next_id, "task": task})
    next_id += 1
    return generate_html()

# 3. POST: Delete a task by its ID
@app.post("/delete/{todo_id}", response_class=HTMLResponse)
def delete_task(todo_id: int):
    global todo_db
    todo_db = [todo for todo in todo_db if todo["id"] != todo_id]
    return generate_html()