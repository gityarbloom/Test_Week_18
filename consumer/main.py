from redis_connection import *
from datetime import datetime
from mongo_connection import *
import json



r = redis.Redis("localhost", 6379)



while True:

    notification = r.brpop("queue_urgent", 60)
    border_data = json.loads(notification[1].decode('utf-8'))
    border_data["time_insertion"] = str(datetime.now().isoformat())

    insert_to_mongo(border_data)

    notification = r.brpop("queue_normal", 60)
    border_data = json.loads(notification[1].decode('utf-8'))
    border_data["time_insertion"] = str(datetime.now().isoformat())

    insert_to_mongo(border_data)