from redis_connection import *
from datetime import datetime
from mongo_connection import *
import json


while True:

    notification = r.brpop("queue_urgent", 60)

    if not notification:
        notification = r.brpop("queue_normal", 60)

    if not notification:
        continue
    
    border_data = json.loads(notification[1].decode('utf-8'))
    border_data["time_insertion"] = str(datetime.now().isoformat())

    insert_to_mongo(border_data)