import time
import subprocess

while True:
    print("Auto retraining started...")
    subprocess.call(["python", "trainmodel.py"])
    print("Next run in 24 hours...")
    time.sleep(86400)