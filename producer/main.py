from redis_connection import *
from priority_logic import *




with open("data/border_alerts.json") as border_alerts_file:
    border_alerts = json.load(border_alerts_file)

counter = 0
for notification in border_alerts:
    counter += 1
    notification = setting_priority(notification)
    queue_name = get_queue_name(notification)
    push_to_redis(queue_name, notification, counter)