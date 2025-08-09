from flask import Flask, request, jsonify, render_template
import pickle
from flask_cors import CORS


with open('bmi_predictor.pkl', 'rb') as file:
    model = pickle.load(file)


# instantiate your app
app = Flask(__name__)
CORS(app) 

@app.route("/", methods=['GET'])
def home():
    return "Welcome to Brain Builders IT Firm App deployment demo class"

# define predict route
@app.route("/predict_bmi", methods=['POST'])
def predict_bmi():
    data = request.get_json()

    height = data.get('height', "No height")
    weight = data.get('weight', "No weight")

    if (height == "No height") | (weight == "No weight"):
        return jsonify({
            "error": "Please enter your data in this format: height: value, weight: value"
        })

    try:
        if int(height) or int(weight):

            full_data = [[height, weight]]

            # predict bmi
            pred = model.predict(full_data)


            return jsonify({
                "Predicted BMI": round(pred[0], 2)
            })
    except:
        for k, v in data.items():
            try:
                int(data.get(k))
            except:
                return jsonify({
            "Wrong Data Type": f"Please enter integer as the value for {k}"
        })




if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port debug=False) # Set debug=False for production