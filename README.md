# Flask Image Upload & Simple API Example  
  
This project is a simple API server example using Flask.  
  
## Features  
  
- `/hello`    
  - Returns "Hello, World!" on a GET request.  
  
- `/echo`  
  - Returns the same JSON data you send in a POST or GET request.  
  
- `/upload_image`  
  - Accepts an uploaded image and returns its width and height in the response.  
  
## How to Run  
  
1. Install dependencies:  
    ```  
    pip install flask pillow  
    ```  
  
2. Run the server:  
    ```  
    python first_flask.py  
    ```  
  
3. Example Requests  
  
- `/hello`  
    ```  
    curl http://localhost:5000/hello  
    ```  
  
- `/echo`  
    ```  
    curl -X POST -H "Content-Type: application/json" -d '{"msg": "hi"}' http://localhost:5000/echo  
    ```  
  
- `/upload_image`  
    ```  
    curl -F "file=@your_image.jpg" http://localhost:5000/upload_image  
    ```  
  
## Notes  
  
- For `/upload_image`, the file must be sent as a form-data field named `file`.  # first_flask
