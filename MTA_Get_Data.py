import requests
import time
import math
from google.transit import gtfs_realtime_pb2


# The feed URLs
NQRWurl = 'https://api-endpoint.mta.info/Dataservice/mtagtfsfeeds/nyct%2Fgtfs-nqrw'
_456url = 'https://api-endpoint.mta.info/Dataservice/mtagtfsfeeds/nyct%2Fgtfs'

responseQ = requests.get(NQRWurl)
response6 = requests.get(_456url)

feedQ = gtfs_realtime_pb2.FeedMessage()
feedQ.ParseFromString(responseQ.content)

feed6 = gtfs_realtime_pb2.FeedMessage()
feed6.ParseFromString(response6.content)

# initializing arrays to store arrival times for all trains
SouthQMins = []
South4Mins = []
South5Mins = []
South6Mins = []

# Looping through the two feeds to find train stop time info for the Q and 456 at 86st
for entity in feedQ.entity:
    if entity.HasField('trip_update'):
        for update in entity.trip_update.stop_time_update:
            if update.stop_id == 'Q04S':
                SouthQMins.append(math.floor((update.arrival.time - time.time()) / 60))

for entity in feed6.entity:
    if entity.HasField('trip_update'):
        for update in entity.trip_update.stop_time_update:
            if update.stop_id == '626S' and entity.trip_update.trip.route_id == '4':
                South4Mins.append(math.floor((update.arrival.time - time.time()) / 60))
            elif update.stop_id == '626S' and entity.trip_update.trip.route_id == '5':
                South5Mins.append(math.floor((update.arrival.time - time.time()) / 60))
            elif update.stop_id == '626S' and entity.trip_update.trip.route_id == '6':
                South6Mins.append(math.floor((update.arrival.time - time.time()) / 60))

# Sorting the arrival time arrays
SouthQMins.sort()
South4Mins.sort()
South5Mins.sort()
South6Mins.sort()


# This prints the whole feed in a readable format
print('SouthQMins:', SouthQMins)
print('South4Mins:', South4Mins)
print('South5Mins:', South5Mins)
print('South6Mins:', South6Mins)