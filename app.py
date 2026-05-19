from flask import Flask, render_template
import os
import importlib

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Extension System Core
def load_extensions(app):
    extensions_dir = os.path.join(os.path.dirname(__file__), 'extensions')
    if not os.path.exists(extensions_dir):
        return
    
    app.extensions_list = []
    
    for item in os.listdir(extensions_dir):
        item_path = os.path.join(extensions_dir, item)
        if os.path.isdir(item_path) and not item.startswith('__'):
            try:
                # Import the extension module
                module_name = f'extensions.{item}.main'
                module = importlib.import_module(module_name)
                
                # Check if it has a blueprint and register it
                if hasattr(module, 'blueprint'):
                    app.register_blueprint(module.blueprint, url_prefix=f'/{item}')
                    
                # Store info about loaded extension
                app.extensions_list.append({
                    'name': getattr(module, 'EXTENSION_NAME', item),
                    'description': getattr(module, 'EXTENSION_DESC', 'No description'),
                    'path': f'/{item}'
                })
                print(f"Loaded extension: {item}")
            except Exception as e:
                print(f"Failed to load extension {item}: {e}")

load_extensions(app)

@app.route('/')
def index():
    return render_template('index.html', extensions=getattr(app, 'extensions_list', []))

@app.route('/admin')
def admin():
    return render_template('admin.html', extensions=getattr(app, 'extensions_list', []))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
