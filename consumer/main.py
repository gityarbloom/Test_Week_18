from redis_connection import *
from datetime import datetime
from mongo_connection import *
import json



r = redis.Redis("localhost", 6379)


counter = 1000

while True:
    notification = r.rpop("queue_urgent")
    border_data = json.loads(notification[1].decode('utf-8'))
    border_data["time_insertion"] = str(datetime.now().isoformat())
    insert_to_mongo(border_data)
    counter -= 1
    for i in range(500)       
        notification = r.rpop("queue_normal")
        border_data = json.loads(notification[1].decode('utf-8'))
        border_data["time_insertion"] = str(datetime.now().isoformat())
        insert_to_mongo(border_data)
    counter = 1000