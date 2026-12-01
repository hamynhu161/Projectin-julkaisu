import json

from flask import Flask, Response, request, send_from_directory

# Create a new flask application
app = Flask(__name__)

# Define a new endpoint at route /sum
@app.route("/plus")
# define function that is executed when a request arrives at route /sum
def calculate_sum():
    #Save request arguments to variable args
    args = request.args
    #get numbers from request arguments
    number1 = float(args.get("number1"))
    number2 = float(args.get("number2"))

    #calculate total sum
    total_sum = number1+number2

    #Format return data into a python dictionary 
    response_data = {
        "number1": number1,
        "number2": number2,
        "result": total_sum,
    }

    #return result 
    return response_data

@app.route("/minus/<number1>/<number2>")
def calculate_minus(number1, number2):
    try:
        response = {
            "number1": number1,
            "number2": number2,
            "result": float(number1) - float(number2),
        }
        return response
    except ValueError:
        response = {
            "message": "Invalid number given",
            "status": 400
        }
        json_response = json.dumps(response)
        http_response = Response(response=json_response, status=400, mimetype="application/json")
        return http_response

@app.route("/home")
def serve_home():
    return send_from_directory(app.static_folder, "index.html")

#define error handling for requests to endpoints that don't exist
@app.errorhandler(404)
def page_not_found(error_code):
    response = {
        "message": "Invalid endpoint",
        "status": 404
    }
    json_response = json.dumps(response)
    http_response = Response(response=json_response, status=404, mimetype="application/json")
    return http_response

# Start the application
app.run(host='0.0.0.0', port=3000, use_reloader=True)