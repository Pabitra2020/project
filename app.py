from flask import Flask, render_template, request, jsonify
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="todo_db"
)

cursor = db.cursor(dictionary=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/tasks', methods=['GET'])
def get_tasks():
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    return jsonify(tasks)

@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.json
    task = data['task']

    sql = "INSERT INTO tasks(task) VALUES(%s)"
    cursor.execute(sql, (task,))
    db.commit()

    return jsonify({"message": "Task added"})

@app.route('/tasks/<int:id>', methods=['PUT'])
def update_task(id):
    data = request.json
    status = data['status']

    sql = "UPDATE tasks SET status=%s WHERE id=%s"
    cursor.execute(sql, (status, id))
    db.commit()

    return jsonify({"message": "Updated"})

@app.route('/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):
    sql = "DELETE FROM tasks WHERE id=%s"
    cursor.execute(sql, (id,))
    db.commit()

    return jsonify({"message": "Deleted"})

if __name__ == '__main__':
    app.run(debug=True)