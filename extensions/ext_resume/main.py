from flask import Blueprint, render_template

blueprint = Blueprint('ext_resume', __name__, template_folder='templates')

EXTENSION_NAME = 'Full Resume'
EXTENSION_DESC = 'Education, Skills, Achievements, and Coursework.'

@blueprint.route('/')
def resume_index():
    resume_data = {
        "education": [
            {"school": "Indian Institute of Technology Kanpur", "degree": "M.Tech, Sustainable Energy Engineering", "year": "2025 - 2027", "grade": ""},
            {"school": "Guru Ghasidas Vishwavidyalaya (GGU), Chhattisgarh", "degree": "B.Tech, Civil Engineering", "year": "2020 - 2024", "grade": "CPI: 7.6"},
            {"school": "Dolphin Public School", "degree": "Class XII", "year": "2018", "grade": "72.2%"},
            {"school": "Dolphin Public School", "degree": "Class X", "year": "2016", "grade": "CGPA: 9.4"}
        ],
        "skills": {
            "Programming Languages": "Python, C++, SQL",
            "Machine Learning": "Regression, Classification, Feature Engineering, Model Evaluation",
            "Deep Learning / CV": "YOLOv7, Object Detection",
            "Libraries": "Scikit-learn, Pandas, NumPy, Matplotlib",
            "Tools": "Git, GitHub, Streamlit, Jupyter Notebook"
        },
        "achievements": [
            "Qualified GATE 2025 (Computer Science) with score 531",
            "Qualified GATE 2024 (Computer Science) with score 371"
        ],
        "coursework": ["Machine Learning", "Data Structures and Algorithms", "Computer Organization", "File Processing", "Structured Programming"],
        "hobbies": ["Cricket", "Singing", "Geopolitics", "Philosophy"]
    }
    return render_template('resume.html', data=resume_data)
