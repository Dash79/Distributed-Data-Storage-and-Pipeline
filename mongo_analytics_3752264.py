from pymongo import MongoClient

MONGO_URI = "mongodb+srv://dawit:traffic2025@trafficcluster.xfplwg8.mongodb.net/?appName=trafficCluster"

DB_NAME = "trafficDB"
COLLECTION_NAME = "cleaned_traffic"

def main():
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]

    print("=== Average speed per zone ===")
    pipeline_zone_speed = [
        {
            "$group": {
                "_id": "$zone_id",
                "avgSpeed": {"$avg": "$avg_speed"},
                "count": {"$sum": 1}
            }
        }
    ]
    for doc in collection.aggregate(pipeline_zone_speed):
        print(doc)

    print("\n=== Total vehicles per sensor ===")
    pipeline_sensor_vehicles = [
        {
            "$group": {
                "_id": "$sensor_id",
                "totalVehicles": {"$sum": "$vehicle_count"},
                "records": {"$sum": 1}
            }
        }
    ]
    for doc in collection.aggregate(pipeline_sensor_vehicles):
        print(doc)

    print("\n=== Congested readings (avg_speed < 50) ===")
    for doc in collection.find({"avg_speed": {"$lt": 50}}, {"_id": 0, "traffic_id": 1, "zone_id": 1, "avg_speed": 1}):
        print(doc)

    client.close()

if __name__ == "__main__":
    main()