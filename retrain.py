import subprocess

print("Retraining model...")
subprocess.call(["python", "trainmodel.py"])
print("Retraining completed!")