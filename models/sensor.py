class SensorData:
    def __init__(self, location, aqi):
        self.location = location
        self.aqi = aqi

    def to_dict(self):
        return {
            "location": self.location,
            "aqi": self.aqi
        }