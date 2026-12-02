
from database import search_detections

print("===================================")
print("     DRONE VIDEO SEARCH SYSTEM")
print("===================================")

object_name = input(
    "Enter object to search (person/car/bus): "
)

search_detections(object_name)
