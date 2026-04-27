import matplotlib.pyplot as plt

def plot_aqi(data):
    locations = [d["location"] for d in data]
    aqi = [d["aqi"] for d in data]

    plt.bar(locations, aqi)
    plt.xlabel("Location")
    plt.ylabel("AQI")
    plt.title("Air Quality Index")
    plt.show()