import random


def simulate_readings(count=10):
    readings = []
    for _ in range(count):
        readings.append({
            "temperature": round(random.uniform(55, 95), 1),
            "humidity": round(random.uniform(40, 98), 1),
            "vibration": round(random.uniform(1, 9), 1),
        })
    return readings


def check_alerts(reading):
    alerts = []
    if reading["temperature"] > 80:
        alerts.append("High temperature")
    if reading["humidity"] > 90:
        alerts.append("High humidity")
    if reading["vibration"] > 7:
        alerts.append("High vibration")
    return alerts


def print_summary(readings):
    print("\nSummary")
    for sensor in ("temperature", "humidity", "vibration"):
        values = [reading[sensor] for reading in readings]
        print(f"{sensor}: average {sum(values) / len(values):.1f}, "
              f"minimum {min(values)}, maximum {max(values)}")


def main():
    readings = simulate_readings()
    for index, reading in enumerate(readings, start=1):
        alerts = check_alerts(reading)
        status = ", ".join(alerts) if alerts else "OK"
        print(f"Reading {index}: {reading} -> {status}")
    print_summary(readings)


if __name__ == "__main__":
    main()
