from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class RoomType(BaseModel):
    capability: int
    price: int
    is_booked : bool
    features : list | None = None

rooms = [
    {'id' : 1 , 'capability' : 7 , 'price' : 7500 , 'features':['Drinks' , 'WiFi' , '24-hour'], 'is_booked' : False},
    {'id' : 2 , 'capability' : 15 , 'price' : 15000 , 'features':['Drinks' , 'WiFi'], 'is_booked' : False},
    {'id' : 3 , 'capability' : 10 , 'price' : 8750 , 'features':['Drinks' , 'WiFi' , '24-hour'], 'is_booked' : False},
]

@app.get("/")
def read_root():
    return {'message' : 'test-message'}

@app.get("/rooms/{room_id}")
def check_room(room_id: int):
    return rooms[room_id]

@app.post("/rooms/{room_id}")
def create_room(room_id: int, room_data: RoomType):
    new_id = max(room['room_id'] for room in rooms) + 1

    new_room = {
        'id' : new_id,
        'capability' : room_data['capability'],
        'price' : room_data['price'],
        'features' : room_data['features'],
        'is_booked' : room_data['is_booked']
    }

    rooms.append(new_room)

    return new_room