from flask import Flask, render_template, request
import joblib
from matplotlib.pyplot import text
  

app = Flask(__name__)
# Load the model
loaded_model = joblib.load('Housing_Price_LRM.joblib')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():

    try:
        bedrooms  = float(request.form['bedrooms'])
        bathrooms = float(request.form['bathrooms'])
        sqft_living = float(request.form['sqft_living'])
        sqft_lot = float(request.form['sqft_lot'])
        floors = float(request.form['floors'])
        waterfront = float(request.form['waterfront'])
        view = float(request.form['view'])
        condition = float(request.form['condition'])
        grade = float(request.form['grade'])
        sqft_above= float(request.form['sqft_above'])
        sqft_basement = float(request.form['sqft_basement'])
        yr_built = float(request.form['yr_built'])
        yr_renovated = float(request.form['yr_renovated'])
        zipcode = float(request.form['zipcode'])
        lat = float(request.form['lat'])
        long = float(request.form['long'])
        sqft_living15 = float(request.form['sqft_living15'])
        sqft_lot15 = float(request.form['sqft_lot15'])
        

        # Make prediction
        prediction = loaded_model.predict([[bedrooms, bathrooms, sqft_living, sqft_lot, floors, waterfront, view, condition, grade, sqft_above, sqft_basement, yr_built, yr_renovated, zipcode, lat, long, sqft_living15, sqft_lot15]])
        output = round(prediction[0], 2)

        return render_template(
            'index.html',
            prediction_text=f'Predicted House Price is {output}'
        )

    except Exception as e:
        return render_template(
            'index.html',
            prediction_text=f'Error: {str(e)}'
        )

if __name__ == "__main__":
    app.run(debug=True)