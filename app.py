from flask import Flask, request, jsonify
import pickle
import pandas as pd

app = Flask(__name__)

model = pickle.load(open('model/model.pkl', 'rb'))

@app.route('/')
def home():
    return "IoT Predictive Maintenance API Running"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    input_df = pd.DataFrame([data])

    prediction = model.predict(input_df)[0]

    return jsonify({
        "failure_prediction": int(prediction)  # 1 = Failure Risk, 0 = Normal
    })

@app.route('/export_csv', methods=['GET'])
def export_csv():
    df = pd.read_csv('data/sensor_data.csv')
    model = pickle.load(open('model/model.pkl', 'rb'))

    df['failure_risk'] = model.predict(df.drop('target', axis=1))

    df.to_csv('output/maintenance_export.csv', index=False)

    return "CSV exported for Power BI"

if __name__ == '__main__':
    app.run(debug=True)