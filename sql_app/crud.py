#ORMオブジェクト↔︎SQLのリクエスト(DB操作)のやり取りを定義
#リクエスト：ORMオブジェクトはPython上で作成されて、セッション上に追加される
#レスポンス：ORMオブジェクトはセッション上で作成されて、Python上に追加される
#JSON↔︎ORMオブジェクトのやり取りはmain.pyで定義

from sqlalchemy.orm import Session
from . import models, schemas
from fastapi import HTTPException

#return：取得したORMオブジェクトを呼び出し元(main.pyの@app.get())に返す
#db.query：Python形式のDB操作(=ORMクラスに対するクエリオブジェクト)を作成する
#.all()：Python形式のDB操作を元にSQLを生成してDBへ送信し、取得した行データをORMオブジェクトとして返す
def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

def get_rooms(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Room).offset(skip).limit(limit).all()

def get_bookings(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Booking).offset(skip).limit(limit).all()

#return：取得したORMオブジェクトを呼び出し元(main.pyの@app.create())に返す
#models.User()：Python上に新しいORMオブジェクトを作成
#db.add()：ORMオブジェクト(db_user)をセッションに登録
#db.commit()：セッションに登録されたORMオブジェクトをSQL変換・DB送信してDBテーブル(users)に行データを追加する
#db.refresh()：DBテーブル(users)に追加された行データをORMオブジェクトに反映する
def create_user(db: Session, user: schemas.User):
    db_user = models.User(username=user.username)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def create_room(db: Session, room: schemas.Room):
    db_room = models.Room(room_name=room.room_name, capacity=room.capacity)
    db.add(db_room)
    db.commit()
    db.refresh(db_room)
    return db_room

def create_booking(db: Session, booking: schemas.Booking):
    db_booked = db.query(models.Booking).\
        filter(models.Booking.room_id == booking.room_id).\
        filter(models.Booking.end_datetime > booking.start_datetime).\
        filter(models.Booking.start_datetime < booking.end_datetime).\
        all()
    # 重複するデータがなければ
    if len(db_booked) == 0:
        db_booking = models.Booking(
            user_id = booking.user_id,
            room_id = booking.room_id,
            booked_num = booking.booked_num,
            start_datetime = booking.start_datetime,
            end_datetime = booking.end_datetime
        )
        db.add(db_booking)
        db.commit()
        db.refresh(db_booking)
        return db_booking
    else:
        raise HTTPException(status_code=404, detail="Already booked")
