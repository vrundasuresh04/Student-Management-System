from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root@04",
    database="student_db"
)

cursor = db.cursor()

@app.route("/")
def home():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    return render_template("index.html", students=data)

@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"]
    roll = request.form["roll"]
    dept = request.form["dept"]
    marks = request.form["marks"]

    cursor.execute(
    "INSERT INTO students (name, roll, department, marks) VALUES (%s, %s, %s, %s)",
    (name, roll, dept, marks)
)

    return redirect("/")   # ✅ THIS LINE FIXES THE ERROR

@app.route("/delete/<int:id>")
def delete_student(id):
    cursor.execute("DELETE FROM students WHERE id = %s", (id,))
    db.commit()
    return redirect("/")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):
    if request.method == "POST":
        name = request.form["name"]
        roll = request.form["roll"]
        dept = request.form["dept"]
        marks = request.form["marks"]

        "UPDATE students SET name=%s, roll=%s, department=%s, marks=%s WHERE id=%s"

        return redirect("/")

    cursor.execute("SELECT * FROM students WHERE id=%s", (id,))
    student = cursor.fetchone()
    return render_template("edit.html", student=student)



    cursor.execute(
        "INSERT INTO students VALUES (NULL, %s, %s, %s, %s)",
        (name, roll, dept, marks)
    )
    db.commit()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
