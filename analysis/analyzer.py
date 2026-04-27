import numpy as np

def analyze_data(data):
    if not data:
        print("No data")
        return

    aqi_values = [d["aqi"] for d in data]
    arr = np.array(aqi_values)

    print("Average AQI:", np.mean(arr))
    print("Max AQI:", np.max(arr))
    print("Min AQI:", np.min(arr))