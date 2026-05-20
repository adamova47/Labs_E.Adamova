import time
import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

QUEUE_NAME = "jobs"

print("Blocking consumer started...")

while True:
    _, job = r.blpop(QUEUE_NAME)

    print(f"Processing: {job}")
    time.sleep(2)
    print(f"Done: {job}")