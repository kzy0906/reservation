#ORMクラス(models.pyで定義)からオブジェクトを生成する
#CRUD操作(crud.pyで定義)を実行する
#セッションのクラス(database.pyで定義)からセッションを生成する

from typing import List
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import crud, models, schemas
from .database import SessionLocal, engine

#ORMクラスからDBテーブルを生成する(DBテーブル内のデータは@app.post()で生成)
#Base.metadata：Baseから継承したORMクラスのテーブル設計情報(models.pyで定義)の集まり
#create_all：テーブル設計情報をもとにSQLAlchemyがSQL文を発行してDBテーブルを作成する
#bind=engine：どのDBに接続(engine)して実行するかを指定する
models.Base.metadata.create_all(bind=engine)

#APIアプリを定義する
app = FastAPI()

#セッション(engine→DBの接続)を生成する関数を定義
#try：エラー発生の可能性がある処理を実行するための構文
#yield：値を1つ返して関数を一時停止(returnは値を返して関数を終了)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#フロントエンド(app.py)のrquests.get()のリクエストを受け取り、read_users関数を実行するAPI
#crud.pyのget_users関数を呼び出し、DBテーブル(users)のデータをORMオブジェクトとして取得する
#read_users関数で取得したORMオブジェクトはresponse_modelで指定したUser型(schemas.pyで定義)に変換されて、JSONとしてフロントエンドへレスポンスを返す
@app.get("/users", response_model=List[schemas.User])
async def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = crud.get_users(db, skip=skip, limit=limit)
    return users

@app.get("/rooms", response_model=List[schemas.Room])
async def read_rooms(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    rooms = crud.get_rooms(db, skip=skip, limit=limit)
    return rooms

@app.get("/bookings", response_model=List[schemas.Booking])
async def read_bookings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    bookings = crud.get_bookings(db, skip=skip, limit=limit)
    return bookings


#フロントエンド(app.py)のrequests.post()のリクエストを受け取り、create_user()関数を実行するAPI
#crud.pyのcreate_user関数を呼び出し、DBテーブル(users)に新しい行データを追加し、追加したデータをORMオブジェクトとして取得する
#create_users関数で取得したORMオブジェクトはresponse_modelで指定したUser型(schemas.pyで定義)に変換されて、JSONとしてフロントエンドへレスポンスを返す
@app.post("/users", response_model=schemas.User)
async def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db=db, user=user)

@app.post("/rooms", response_model=schemas.Room)
async def create_room(room: schemas.RoomCreate, db: Session = Depends(get_db)):
    return crud.create_room(db=db, room=room)

@app.post("/bookings", response_model=schemas.Booking)
async def create_booking(booking: schemas.BookingCreate, db: Session = Depends(get_db)):
    return crud.create_booking(db=db, booking=booking)
