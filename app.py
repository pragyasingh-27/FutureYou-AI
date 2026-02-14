from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database
def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            interest TEXT,
            skill TEXT,
            work_style TEXT,
            recommendation TEXT
        )
    """)
    conn.commit()
    conn.close()

def recommend_career(interest, skill, work_style):
    if interest == "Tech" and skill == "Coding":
        return "Software Developer"
    elif interest == "Research" and skill == "Maths":
        return "Data Scientist"
    elif interest == "Design" and skill == "Creativity":
        return "UI/UX Designer"
    elif interest == "Business" and skill == "Communication":
        return "Marketing Manager"
    else:
        return "Project Manager"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        interest = request.form["interest"]
        skill = request.form["skill"]
        work_style = request.form["work_style"]

        recommendation = recommend_career(interest, skill, work_style)

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (interest, skill, work_style, recommendation) VALUES (?, ?, ?, ?)",
                       (interest, skill, work_style, recommendation))
        conn.commit()
        conn.close()

        return render_template("result.html", recommendation=recommendation)

    return render_template("index.html")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)