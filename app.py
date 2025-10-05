# app.py

from flask import Flask, render_template

# Initialize the Flask application
# IMPORTANT: We explicitly tell Flask the name of the static folder 
# and the URL path to serve static files (like videos)
app = Flask(__name__, static_folder='static', static_url_path='/static')


# Define the route for the home page ("/")
@app.route('/')
def home():
    """Renders the index.html template from the 'templates' folder."""
    return render_template('index.html')


# Run the application
if __name__ == '__main__':
    print("🚀 Starting Flask server...")
    # Make sure to run this file from the root 'stellar-stories' directory
    # The server is a development server; use smaller video files for best results.
    app.run(debug=True, port=5000,host="0.0.0.0")
    print("Server stopped.")