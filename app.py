from modules.skills.matcher import analyze_skill_gap
from flask import Flask, render_template
from config import SECRET_KEY, UPLOAD_FOLDER, MAX_CONTENT_LENGTH
from modules.recommendations.recommender import get_learning_resources

app = Flask(__name__)

app.config["SECRET_KEY"] = SECRET_KEY
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH


@app.route("/")
def home():
    return "Welcome to Smart AI - Student Skill Gap Analyzer!"


@app.route("/recommendations")
def recommendations_page():

    missing_skills = ["Django", "Git", "OOP"]

    recommendations = get_learning_resources(missing_skills)

    return render_template(
        "recommendations.html",
        recommendations=recommendations
    )

@app.route("/skill-gap")
def skill_gap_page():

    student_skills = ["Python", "SQL", "HTML", "CSS"]

    required_skills = ["Python", "SQL", "Django", "Git", "OOP", "HTML"]

    result = analyze_skill_gap(student_skills, required_skills)

    return render_template(
        "skill_gap.html",
        result=result
    )
if __name__ == "__main__":
    app.run(debug=True)
