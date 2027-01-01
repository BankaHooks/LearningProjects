from fastapi import FastAPI , HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class RoomType(BaseModel):
    capacity: int
    price: int
    features : list[str] = Field(default_factory=list)
    is_booked : bool = False
    
class UpdateRoom(BaseModel):
    capacity: int | None = None
    price: int | None = None
    features : list | None = None
    is_booked : bool | None = None

class UserType(BaseModel):
    Name : str
    Age : int
    Booked_room : RoomType
    username : str
    password : str  

rooms = [
    {'id' : 1 , 'capacity' : 7 , 'price' : 7500 , 'features':['Drinks' , 'WiFi' , '24-hour'], 'is_booked' : False},
    {'id' : 2 , 'capacity' : 15 , 'price' : 15000 , 'features':['Drinks' , 'WiFi'], 'is_booked' : False},
    {'id' : 3 , 'capacity' : 10 , 'price' : 8750 , 'features':['Drinks' , 'WiFi' , '24-hour'], 'is_booked' : True}
]

users = [
    {'id' : 1 , 'Name' : 'Alice' , 'Age' : 18 , 'Booked_room' : None , 'username' : 'GirlTest1', 'password' : 'qwerty'},
    {'id' : 2 , 'Name' : 'Mike' , 'Age' : 36 , 'Booked_room' : None , 'username' : 'BoyTest1', 'password' : '654321'},
    {'id' : 3 , 'Name' : 'Joe' , 'Age' : 44 , 'Booked_room' : None, 'username' : 'BoyTest2', 'password' : '123456'}
]

@app.get("/")
def read_root():
    return {'message' : 'test-message'}

@app.get("/rooms/{room_id}")
def check_room(room_id: int):
    for room in rooms:
        if room['id'] == room_id:
            return room
    raise HTTPException(status_code=404, detail=f'Room with id {room_id} not found.')

@app.get("/rooms/")
def all_rooms(check_booked: bool = True):
    if check_booked == True:
        return [room for room in rooms if room['is_booked'] == False]
    else:
        return rooms

@app.post("/rooms/{room_id}")
def create_room(room_data: RoomType):
    new_id = max(room['id'] for room in rooms) + 1

    new_room = {
        'id' : new_id,
        'capacity' : room_data.capacity,
        'price' : room_data.price,
        'features' : room_data.features,
        'is_booked' : room_data.is_booked
    }

    rooms.append(new_room)

    return new_room


@app.delete("/rooms/{room_id}")
def delete_room(room_id: int):
    for room in rooms:
        if room['id'] == room_id:
            rooms.remove(room)
            return {'message' : f'Room with id {room_id} has been deleted'}
    raise HTTPException(status_code=404, detail=f'Room with id {room_id} not found.')


@app.patch("/rooms/{room_id}")
def update_room(room_id: int, room_update: UpdateRoom):
    room_to_update = next((room for room in rooms if room['id'] == room_id))
    
    if not room_to_update:
        raise HTTPException(status_code=404, detail=f'Room with id {room_id} not found.')
                
    updated_room_data = room_update.model_dump(exclude_unset=True)
    room_to_update.update(updated_room_data)
    return room_to_update

@app.get("/users/{username}")
def user_login(username: str , password : str):
    for user in users:
        if user['username'] == username:
            if user['password'] == password:
                return user
            else:
                return {'message' : 'Incorrect password'}
        else:
            return {'message' : 'Incorrect username'}
        
@app.post("/users/{username}")
def user_signin(user_data: UserType):
    new_id = max(user['id'] for user in users) + 1
    
    new_user = {
        'id' : new_id,
        'Name' : user_data.Name,
        'Age' : user_data.Age,
        'username' : user_data.username,
        'password' : user_data.password,
        'Booked_room' : user_data.Booked_room
    }
    
    users.append(new_user)
    
    return new_user

@app.get("/users/booked/{username}")
def check_booked(username: str):
    for user in users:
        if user['username'] == username:
            if user['Booked_room'] is not None:
                return {'message' : 'Your booked room is:' , 'output' : user['Booked_room']}
            else:
                return {'message' : f'User with username {username} has no booked room.'}
            
@app.put("/rooms/{room_id}/{username}/book")
def book_room(room_id: int, username: str):
        for room in rooms:
            if room['id'] == room_id:
                for user in users:
                    if user['username'] == username:
                        if room['is_booked'] == False:
                            room['is_booked'] = True
                            user['Booked_room'] = room 
                            return {'message' : f'Room with id {room_id} has been booked.'}
                        else:
                            return {'message' : f'Room with id {room_id} is already booked.'}
        raise HTTPException(status_code=404, detail=f'Room with id {room_id} or User with username - {username} not found.')

@app.put("/rooms/{room_id}/{username}/unbook")
def cancel_book(room_id: int, username: str):
    for room in rooms:
            if room['id'] == room_id:
                for user in users:
                    if user['username'] == username:
                        if room['is_booked'] == True:
                            room['is_booked'] = False
                return {'message' : f'Room with id {room_id} has been unbooked.'}
            else:
                return {'message' : f'Room with id {room_id} is not booked.'}
    raise HTTPException(status_code=404, detail=f'Room with id {room_id} not found.')