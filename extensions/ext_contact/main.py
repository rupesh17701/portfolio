from flask import Blueprint, render_template, request

blueprint = Blueprint('ext_contact', __name__, template_folder='templates')

EXTENSION_NAME = 'Contact Form'
EXTENSION_DESC = 'Allow visitors to send you messages directly.'

@blueprint.route('/', methods=['GET', 'POST'])
def contact_index():
    success = False
    if request.method == 'POST':
        # In a real app, send email or save to DB here
        success = True
    return render_template('contact.html', success=success)
