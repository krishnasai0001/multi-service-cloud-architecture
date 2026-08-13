import redis
import time

r = redis.Redis(host="redis", port=6379, decode_responses=True)

print("Worker started. Waiting for jobs...")

while True:
    job = r.blpop("jobs", timeout=5)

    if job:
        queue_name, task = job
        print(f"Processing job: {task}")

    time.sleep(1)
