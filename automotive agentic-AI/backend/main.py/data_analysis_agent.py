import pandas as pd

def analyze_vehicle(vehicle_id):
    data = pd.read_csv("data/vehicle_telematics.csv")
    vehicle_data = data[data["vehicle_id"] == vehicle_id]

    avg_temp = vehicle_data["engine_temp"].mean()
    avg_vibration = vehicle_data["vibration"].mean()

    return {
        "engine_temp": avg_temp,
        "vibration": avg_vibration
    }
