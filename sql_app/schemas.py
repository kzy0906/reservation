#Pydanticクラス：フロントエンドのJSONデータ↔︎Pythonオブジェクトの変換
#ORMクラス：Python↔︎DBテーブルの変換
#セッション(SQLAlchemy)：ORMオブジェクト→SQLの変換

import datetime
from pydantic import BaseModel, Field

#リクエスト用のクラス
#streamlitアプリ→FastAPIアプリ(/bookings)のリクエストをPythonオブジェクトに変換する
class BookingCreate(BaseModel):
    user_id: int
    room_id: int
    booked_num: int
    start_datetime: datetime.datetime
    end_datetime: datetime.datetime

#レスポンス用のクラス
#ORMオブジェクトをJSONデータに変換してレスポンスするためのクラス
#BookingCreateにbooking_idを追加した形    
class Booking(BookingCreate):
    booking_id: int

    class Config:
        orm_mode = True
    
class UserCreate(BaseModel):
    username: str = Field(max_length=12)

class User(UserCreate):
    user_id: int

    class Config:
        orm_mode = True

class RoomCreate(BaseModel):
    room_name: str = Field(max_length=12)
    capacity: int

class Room(RoomCreate):
    room_id: int

    class Config:
        orm_mode = True
