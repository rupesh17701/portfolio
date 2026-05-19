from flask import Blueprint, render_template

blueprint = Blueprint('ext_projects', __name__, template_folder='templates')

EXTENSION_NAME = 'Projects Showcase'
EXTENSION_DESC = 'A beautiful grid of your recent work.'

@blueprint.route('/')
def projects_index():
    sample_projects = [
        {
            "title": "Machine Learning Based Sorting of E-Waste (PCB Sorting)", 
            "desc": "M.Tech Thesis at IIT Kanpur. Developing machine learning models to classify printed circuit boards (PCB) from mixed electronic waste to improve automated sorting systems for sustainable e-waste recycling.",
            "link": "#"
        },
        {
            "title": "Prediction of Compressive Strength of Concrete", 
            "desc": "Developed predictive models (Linear Regression, SVM, Random Forest) to estimate compressive strength of concrete. Evaluated using RMSE and R² metrics.",
            "link": "#"
        },
        {
            "title": "PPE Kit Detection using YOLOv7", 
            "desc": "Developed a real-time computer vision system for detecting PPE kits in images and videos using the YOLOv7 architecture.",
            "link": "#"
        },
        {
            "title": "Household CO2 Emission Calculator", 
            "desc": "Developed a web application using Python and Streamlit to estimate household carbon emissions and designed a sustainability metric called Green Score.",
            "link": "https://rupeshgreenscore.streamlit.app"
        }
    ]
    return render_template('projects.html', projects=sample_projects)
