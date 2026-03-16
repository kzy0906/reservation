#ORMクラス(=DBテーブルに対応した型)を定義
#ORMクラスから作られたオブジェクト=対応するDBテーブルの行データを表すPythonインスタンス
#ORMオブジェクトはSessionに置くことで、SQL文が自動生成されてDB操作する

from sqlalchemy import Column, ForeignKey, Integer, String, DateTime
from .database import Base

#ORMクラス：User
#DBテーブル：users
#__tablename__はORMクラスが対応するDBテーブルを定義
class User(Base):
    __tablename__ = 'users'

    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)

class Room(Base):
    __tablename__ = 'rooms'

    room_id = Column(Integer, primary_key=True, index=True)
    room_name = Column(String, unique=True, index=True)
    capacity = Column(Integer)

class Booking(Base):
    __tablename__ = 'bookings'

    booking_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.user_id', ondelete='SET NULL'), nullable=False)
    room_id = Column(Integer, ForeignKey('rooms.room_id', ondelete='SET NULL'), nullable=False)
    booked_num = Column(Integer)
    start_datetime = Column(DateTime, nullable=False)
    end_datetime = Column(DateTime, nullable=False)

