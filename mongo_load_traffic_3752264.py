import csv
from pymongo import MongoClient

# Your Atlas connection string
MONGO_URI = "mongodb+srv://dawit:traffic2025@trafficcluster.xfplwg8.mongodb.net/?appName=trafficCluster"

CSV_FILE = "cleaned_traffic_3752264.csv"
DB_NAME = "trafficDB"
COLLECTION_NAME = "cleaned_traffic"

def main():
    # 1) Connect to MongoDB Atlas
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]

    # Optional: clear the collection so we don't duplicate on re-run
    collection.delete_many({})

    # 2) Read cleaned CSV
    docs = []
    with open(CSV_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Convert types
            row["vehicle_count"] = int(row["vehicle_count"])
            row["avg_speed"] = float(row["avg_speed"])
            # Leave traffic_id, sensor_id, zone_id, timestamp as strings
            docs.append(row)

    # 3) Insert into MongoDB
    if docs:
        result = collection.insert_many(docs)
        print(f"Inserted {len(result.inserted_ids)} documents into {DB_NAME}.{COLLECTION_NAME}")
    else:
        print("No documents to insert.")

    # 4) Show one sample document
    sample = collection.find_one({})
    print("Sample document from MongoDB:")
    print(sample)

    client.close()

if __name__ == "__main__":
    main()