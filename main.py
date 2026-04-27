from models.sensor import SensorData
from utils.validators import validate_aqi
from utils.file_ops import save_data, load_data
from analysis.analyzer import analyze_data
from analysis.visualizer import plot_aqi

data_list = load_data()

def add_record():
    location = input("Enter Location: ")
    aqi = int(input("Enter AQI: "))

    if validate_aqi(aqi):
        record = SensorData(location, aqi)
        data_list.append(record.to_dict())
        save_data(data_list)
        print("Record Added!")
    else:
        print("Invalid AQI")

def display():
    for d in data_list:
        print(d)

def menu():
    while True:
        print("\n1.Add 2.View 3.Analysis 4.Chart 5.Exit")
        ch = int(input("Choice: "))

        if ch == 1:
            add_record()
        elif ch == 2:
            display()
        elif ch == 3:
            analyze_data(data_list)
        elif ch == 4:
            plot_aqi(data_list)
        elif ch == 5:
            break

menu()