#Pythonアプリ→DB接続の土台(共通設定)を作る
#DB側の接続窓口(URL)とPython側の接続窓口(engine)を定義
#セッション(DBとPythonアプリの間にある作業空間)のクラスを定義
#ORMの親クラス(=ORMクラスを作るための型)を定義

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

#DB側の接続窓口(URL)を定義
SQLALCHEMY_DATABASE_URL = 'sqlite:///./sql_app.db'

#Python側の接続窓口(engine)を定義
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={'check_same_thread': False}
)

#セッションの型を定義
#セッションの生成はmain.pyで定義
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#ORMの親クラスを定義
#ORMクラスはmodels.pyで定義
Base = declarative_base()