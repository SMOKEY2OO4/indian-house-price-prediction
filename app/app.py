from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# -----------------------------------
# Load Model
# -----------------------------------

model = joblib.load(
    '../models/indian_house_price_model.pkl'
)

# -----------------------------------
# Indian Currency Formatter
# -----------------------------------

def format_price(price):

    if price >= 10000000:

        return f"₹ {price/10000000:.2f} Cr"

    else:

        return f"₹ {price/100000:.2f} Lakhs"

# -----------------------------------
# Routes
# -----------------------------------

@app.route('/', methods=['GET', 'POST'])

def index():

    prediction = None
    insights = []

    if request.method == 'POST':

        try:

            input_data = pd.DataFrame([{

                'CityType': request.form['CityType'],

                'LocalityType': request.form['LocalityType'],

                'BHK': request.form['BHK'],

                'SquareFeet': int(request.form['SquareFeet']),

                'Furnishing': request.form['Furnishing'],

                'Parking': request.form['Parking'],

                'PropertyAge': int(request.form['PropertyAge']),

                'NearbyMetro': request.form['NearbyMetro'],

                'NearbySchool': request.form['NearbySchool'],

                'NearbyHospital': request.form['NearbyHospital'],

                'GatedSecurity': request.form['GatedSecurity'],

                'FloorNumber': int(request.form['FloorNumber']),

                'RoadConnectivity': request.form['RoadConnectivity']

            }])

            predicted_price = model.predict(input_data)[0]

            formatted_price = format_price(predicted_price)

            # -----------------------------------
            # Smart Insights
            # -----------------------------------

            if predicted_price >= 20000000:

                insights.append(
                    "Luxury premium property segment"
                )

            elif predicted_price >= 8000000:

                insights.append(
                    "Strong mid-range investment property"
                )

            else:

                insights.append(
                    "Affordable housing segment"
                )

            if request.form['CityType'] == 'Metro':

                insights.append(
                    "Metro city properties usually appreciate faster"
                )

            if request.form['LocalityType'] == 'Premium':

                insights.append(
                    "Premium locality boosts resale value"
                )

            if request.form['NearbyMetro'] == 'Yes':

                insights.append(
                    "Metro connectivity improves demand"
                )

            if request.form['GatedSecurity'] == 'Yes':

                insights.append(
                    "Gated security increases buyer preference"
                )

            if int(request.form['PropertyAge']) > 20:

                insights.append(
                    "Older properties may require renovation"
                )

            prediction = formatted_price

        except Exception as e:

            prediction = f"Error: {str(e)}"

    return render_template(
        'index.html',
        prediction=prediction,
        insights=insights
    )

# -----------------------------------
# Run App
# -----------------------------------

if __name__ == '__main__':

    app.run(debug=True)