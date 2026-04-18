# IoT Sensor Monitoring with Predictive Maintenance

## 🚀 Features
- Predict machine failure using ML
- Real-time API predictions
- CSV export for Power BI dashboards
- Auto retraining system
- Docker support

## 🛠 Tech Stack
- Python
- Flask
- Scikit-learn
- Power BI

## ▶️ Run Project

### Train Model
python trainmodel.py

### Run API
python app.py

### Predict API (POST)
{
  "temperature": 85,
  "pressure": 40,
  "vibration": 0.9,
  "humidity": 50,
  "run_time": 1800,
  "load": 80
}

### Export CSV
http://127.0.0.1:5000/export_csv

## 🐳 Docker
docker build -t iot .
docker run -p 5000:5000 iot