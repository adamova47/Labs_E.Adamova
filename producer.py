import time
import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

QUEUE_NAME = "jobs"

for i in range(1, 11):
    message = f"job-{i}"
    r.rpush(QUEUE_NAME, message)
    print(f"Produced: {message}")
    time.sleep(0.5)

print("Finished producing jobs.")