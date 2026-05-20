import csv
import json
import requests

ES_URL = "http://localhost:9200"
INDEX = "cities"
CSV_FILE = "world-cities.csv"

mapping = {
    "mappings": {
        "properties": {
            "name": {"type": "text"},
            "country": {"type": "keyword"},
            "subcountry": {"type": "keyword"},
            "geonameid": {"type": "integer"}
        }
    }
}

# Delete old index if it exists
requests.delete(f"{ES_URL}/{INDEX}")

# Create index with mapping
response = requests.put(
    f"{ES_URL}/{INDEX}",
    headers={"Content-Type": "application/json"},
    data=json.dumps(mapping)
)

print("Create index:", response.status_code, response.text)

# Import CSV rows
with open(CSV_FILE, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for i, row in enumerate(reader, start=1):
        doc = {
            "name": row["name"],
            "country": row["country"],
            "subcountry": row["subcountry"],
            "geonameid": int(row["geonameid"])
        }

        response = requests.post(
            f"{ES_URL}/{INDEX}/_doc/{i}",
            headers={"Content-Type": "application/json"},
            data=json.dumps(doc)
        )

        print(i, response.status_code)

        # Import only first 500 rows, enough for the lab
        if i >= 500:
            break

print("Import finished.")