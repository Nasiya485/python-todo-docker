from flask import Flask, render_template, request, redirect, url_for, flash
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-this'

TODO_FILE = 'todos.json'

def load_todos():
    """Load todos from JSON file"""
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, 'r') as f:
            return json.load(f)
    return []

def save_todos(todos):
    """Save todos to JSON file"""
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f, indent=2)

@app.route('/')
def index():
    """Display all tasks"""
    todos = load_todos()
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['POST'])
def add_todo():
    """Add a new task"""
    title = request.form.get('title', '').strip()
    if title:
        todos = load_todos()
        new_todo = {
            'id': len(todos) + 1,
            'title': title,
            'completed': False,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        todos.append(new_todo)
        save_todos(todos)
        flash('✅ Task added successfully!', 'success')
    else:
        flash('❌ Task cannot be empty!', 'error')
    return redirect(url_for('index'))

@app.route('/complete/<int:todo_id>')
def complete_todo(todo_id):
    """Mark task as completed"""
    todos = load_todos()
    for todo in todos:
        if todo['id'] == todo_id:
            todo['completed'] = True
            flash('🎉 Task marked as completed!', 'success')
            break
    save_todos(todos)
    return redirect(url_for('index'))

@app.route('/delete/<int:todo_id>')
def delete_todo(todo_id):
    """Delete a task"""
    todos = load_todos()
    todos = [todo for todo in todos if todo['id'] != todo_id]
    # Reassign IDs
    for idx, todo in enumerate(todos, 1):
        todo['id'] = idx
    save_todos(todos)
    flash('🗑️ Task deleted successfully!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)