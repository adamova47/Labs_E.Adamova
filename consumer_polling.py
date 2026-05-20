import time
import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

QUEUE_NAME = "jobs"

print("Polling consumer started...")

while True:
    job = r.lpop(QUEUE_NAME)

    if job is None:
        print("No job, waiting...")
        time.sleep(1)
        continue

    print(f"Processing: {job}")
    time.sleep(2)
    print(f"Done: {job}")