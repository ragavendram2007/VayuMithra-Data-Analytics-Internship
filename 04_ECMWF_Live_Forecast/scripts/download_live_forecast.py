
import os
from ecmwf.opendata import Client

OUT = os.path.join(os.path.dirname(__file__), '..', 'data',
                   'ecmwf_live_rameshwaram.grib2')
os.makedirs(os.path.dirname(OUT), exist_ok=True)

AREA = [9.6, 79.1, 9.0, 79.6]  # N W S E

client = Client(source='ecmwf')
client.retrieve(
    time=0, stream='oper', type='fc',
    step=24, param='2t',
    area=AREA,
    target=OUT,
)
print('Saved', OUT)
