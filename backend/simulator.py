import random
from datetime import datetime

def generate_sensor_data():
    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "temperature": random.randint(20, 40),
        "humidity": random.randint(30, 90),
        "sensor_status": random.choice(["ONLINE", "ONLINE", "MAINTENANCE"]),
        "environment": random.choice(["NORMAL", "RAINY", "FOGGY", "WINDY"]),
        "event": random.choice([
            "Normal Activity",
            "Environmental Change",
            "Unusual Simulated Activity",
            "Sensor Maintenance"
        ])
    }