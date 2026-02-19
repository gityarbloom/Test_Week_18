from dotenv import load_dotenv
import redis
import json
import os


load_dotenv()
redis_host = os.getenv("REDIS_HOST")
redis_port = os.getenv("REDIS_PORT")


try:
    r = redis.Redis(redis_host, redis_port, decode_responses=True)
except Exception as e:
    raise Exception(f"\n\nField to connect to redis\n\n")


def push_to_redis(queue: str, notification: dict, count: int):
    r.lpush(queue, json.dumps(notification))
    print(f"Notification {count} pushed to queue {queue}")