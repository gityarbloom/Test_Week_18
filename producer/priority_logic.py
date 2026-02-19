


def setting_priority(obj: dict):
    obj["priority"] = "NORMAL"
    if obj["weapons_count"] > 0 or obj["distance_from_fence_m"] <= 50 or obj["people_count"] >= 8 or obj["vehicle_type"] == "truck":
        obj["priority"] = "URGENT"
    elif (obj["distance_from_fence_m"] <= 150 and obj["people_count"] >= 4) or (obj["vehicle_type"] == "jeep" and obj["people_count"] >= 3):
        obj["priority"] = "URGENT"
    return obj


def get_queue_name(obj: dict):
    if obj["priority"] == "URGENT":
        return "queue_urgent"
    return "queue_normal"