import json
import csv

RAW_FILE = "raw_master_traffic_3752264.json"
CLEAN_JSON = "cleaned_traffic_3752264.json"
CLEAN_CSV = "cleaned_traffic_3752264.csv"

def is_empty(value):
    return value is None or value == ""

def main():
    # 1) Load raw JSON
    with open(RAW_FILE, "r") as f:
        raw_data = json.load(f)

    cleaned = []

    for record in raw_data:
        traffic_id = record.get("traffic_id")
        sensor_id = record.get("sensor_id")
        zone_id = record.get("zone_id")
        vehicle_count = record.get("vehicle_count")
        avg_speed = record.get("avg_speed")
        timestamp = record.get("timestamp")

        # --- Cleaning rules (you can describe these in your PDF) ---

        # 1. Drop rows with missing or empty timestamp
        if is_empty(timestamp):
            # print(f"Dropping {traffic_id}: missing timestamp")
            continue

        # 2. Drop rows with missing or empty vehicle_count
        if is_empty(vehicle_count):
            # print(f"Dropping {traffic_id}: missing vehicle_count")
            continue

        # 3. Convert vehicle_count to int if possible
        try:
            vehicle_count = int(vehicle_count)
        except (ValueError, TypeError):
            # print(f"Dropping {traffic_id}: invalid vehicle_count")
            continue

        # 4. Convert avg_speed to number (if it's a string like "50")
        try:
            avg_speed = float(avg_speed)
        except (ValueError, TypeError):
            # print(f"Dropping {traffic_id}: invalid avg_speed")
            continue

        # 5. Drop rows with negative speed
        if avg_speed < 0:
            # print(f"Dropping {traffic_id}: negative avg_speed")
            continue

        # 6. If zone_id is missing or empty, fill with "UNKNOWN"
        if is_empty(zone_id):
            zone_id = "UNKNOWN"

        cleaned.append({
            "traffic_id": traffic_id,
            "sensor_id": sensor_id,
            "zone_id": zone_id,
            "vehicle_count": vehicle_count,
            "avg_speed": avg_speed,
            "timestamp": timestamp
        })

    # 2) Save cleaned JSON
    with open(CLEAN_JSON, "w") as f:
        json.dump(cleaned, f, indent=2)

    # 3) Also export to CSV for Hadoop / MongoDB
    fieldnames = ["traffic_id", "sensor_id", "zone_id",
                  "vehicle_count", "avg_speed", "timestamp"]

    with open(CLEAN_CSV, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cleaned)

    print(f"Raw records: {len(raw_data)}")
    print(f"Cleaned records: {len(cleaned)}")
    print(f"Saved JSON -> {CLEAN_JSON}")
    print(f"Saved CSV  -> {CLEAN_CSV}")


if __name__ == "__main__":
    main()