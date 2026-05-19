from flask_frozen import Freezer
from app import app
import os

# We need to configure the freezer to generate proper URLs for GitHub Pages
# If deployed to https://rupesh1770.github.io/portfolio, FREEZER_BASE_URL should be set
# For now, we'll keep it relative to work on GitHub Pages root or subfolder
app.config['FREEZER_RELATIVE_URLS'] = True

freezer = Freezer(app)

if __name__ == '__main__':
    freezer.freeze()
