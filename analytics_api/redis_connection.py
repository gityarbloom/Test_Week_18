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

def push_to_redis(hash_key: str, hash_dict: dict, time_hold: int =3600):
    try:
        r.hmset(hash_key, hash_dict)
        r.expire(hash_key, time_hold)
        print(f"\n\nOrder {hash_key} \npushed to HASH \n\n")
    except Exception as e:
        raise Exception(f"\n\nField to set it in redis\n\n")

def delete_in_redis(hash_key):
    try:
        r.delete(hash_key)
    except Exception as e:
        raise Exception(f"\n\nField to delete it from redis \n\n")

def pull_from_redis(hash_key: str):
    obj = r.hgetall(hash_key)
    if obj:
        return obj
    return False