from flask import Flask, request, jsonify  # Import Flask framework and request/response utilities  
from PIL import Image                     # Import Pillow for image processing  
  
app = Flask(__name__)                     # Create a Flask application  
  
@app.route('/hello')                      # Handle GET requests to '/hello'  
def hello_world():  
    return 'Hello, World!'                # Return a simple greeting  
  
@app.route('/echo', methods=['POST','GET'])   # Handle POST and GET requests to '/echo'  
def post_echo_call():  
    param = request.get_json()                # Parse JSON data from the request  
    return jsonify(param)                     # Return the parsed JSON as a response  
  
@app.route("/upload_image", methods=['POST','GET'])    # Handle POST and GET requests to '/upload_image'  
def home():  
    img = Image.open(request.files['file'])             # Open the uploaded file as an image  
    width, height = img.size                            # Get the image's width and height  
    return jsonify({"width": width, "height": height})  # Return the dimensions as a JSON response  
  
if __name__ == "__main__":    # Run the app only if this file is executed directly  
    app.run()                 # Start the Flask development server
