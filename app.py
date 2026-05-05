from flask import Flask, render_template, request
import pickle
import numpy as np
import io
import base64

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get inputs
        store = int(request.form['store'])
        holiday = int(request.form['holiday'])
        temp = float(request.form['temp'])
        fuel = float(request.form['fuel'])
        cpi = float(request.form['cpi'])
        unemployment = float(request.form['unemployment'])
        month = int(request.form['month'])
        week = int(request.form['week'])

        features = [[store, holiday, temp, fuel, cpi, unemployment, month, week]]

        prediction = model.predict(features)[0]

        # 🔥 Create visualization
        labels = ['Temp', 'Fuel', 'CPI', 'Unemp']
        values = [temp, fuel, cpi, unemployment]

       
        plt.bar(labels, values)
        plt.title("Input Feature Comparison")

        # Convert plot to image
        img = io.BytesIO()
        plt.savefig(img, format='png')
        img.seek(0)

        plot_url = base64.b64encode(img.getvalue()).decode()

        return render_template('index.html', prediction=round(prediction,2), plot_url=plot_url)

    except:
        return render_template(
    'index.html',
    prediction=round(prediction,2),
    temp=temp,
    fuel=fuel,
    cpi=cpi,
    unemployment=unemployment
)
    try:
        # Get input values
        store = int(request.form['store'])
        holiday = int(request.form['holiday'])
        temp = float(request.form['temp'])
        fuel = float(request.form['fuel'])
        cpi = float(request.form['cpi'])
        unemployment = float(request.form['unemployment'])
        month = int(request.form['month'])
        week = int(request.form['week'])

        # Convert to array
        features = np.array([[store, holiday, temp, fuel, cpi, unemployment, month, week]])

        # Prediction
        prediction = model.predict(features)[0]

        return render_template('index.html', prediction=round(prediction, 2))

    except:
        return render_template('index.html', prediction="Error in input")
    

if __name__ == "__main__":
    app.run(debug=True)