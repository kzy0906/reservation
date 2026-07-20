# 会議室予約アプリ（Meeting Room Booking App）

FastAPI + Streamlit + SQLite で構築した、シンプルな**会議室予約システム**です。
ユーザー・会議室の登録と、重複チェック付きの会議室予約ができます。

> Udemy の FastAPI 講座をベースに作成した学習用プロジェクトです。

<!-- ここにスクリーンショットを挿入（例: Streamlit の予約画面） -->
<!-- ![予約画面](docs/screenshot.png) -->

---

## 特徴

- **ユーザー登録** … ユーザー名を登録
- **会議室登録** … 会議室名と定員を登録
- **会議室予約** … 予約者・会議室・人数・時間を指定して予約
- **バリデーション**
  - 予約人数が会議室の定員を超えないかチェック
  - 開始時刻 < 終了時刻 のチェック
  - 利用時間（9:00〜20:00）のチェック
  - **同じ会議室・同じ時間帯の重複予約を防止**（サーバー側 `crud.py` で判定）

---

## 技術スタック

| 分類 | 使用技術 |
|------|----------|
| 言語 | Python 3.x |
| バックエンド | FastAPI / Uvicorn |
| ORM | SQLAlchemy |
| データ検証 | Pydantic（v1 系） |
| フロントエンド | Streamlit |
| DB | SQLite |
| HTTP通信 | requests |
| 表示整形 | pandas |

---

## ディレクトリ構成

```
udemy_fastapi/
├── app.py              # フロントエンド（Streamlit）: users / rooms / bookings の3画面
├── requirements.txt    # 依存パッケージ
└── sql_app/            # バックエンド（FastAPI）
    ├── __init__.py     # sql_app をパッケージとして扱うための目印
    ├── main.py         # API エンドポイント定義（/users, /rooms, /bookings）
    ├── database.py     # DB接続・セッション・ORM の Base 定義
    ├── models.py       # ORMクラス（users / rooms / bookings テーブル）
    ├── schemas.py      # Pydantic スキーマ（リクエスト / レスポンスの型）
    └── crud.py         # DB操作関数（取得・作成・重複チェック）
```

---

## アーキテクチャ

```
[ ブラウザ ]
     │
     ▼
[ Streamlit (app.py) ]  ── HTTP (requests) ──►  [ FastAPI (sql_app/main.py) ]
   フロントエンド画面                                    API の窓口
                                                          │
                                                          ▼
                                              [ SQLAlchemy ORM (crud/models) ]
                                                          │
                                                          ▼
                                                  [ SQLite (sql_app.db) ]
```

- Streamlit 側でフォーム入力し、`requests` で FastAPI（`http://127.0.0.1:8000`）へリクエスト
- FastAPI が Pydantic で入力を検証し、SQLAlchemy 経由で SQLite を読み書き
- 結果を JSON でフロントへ返し、Streamlit が画面に表示

---

## 動作環境

- Python 3.8 以上を推奨

---

## セットアップ

```bash
# 1. リポジトリを取得
git clone https://github.com/<your-account>/udemy_fastapi.git
cd udemy_fastapi

# 2. 仮想環境を作成して有効化
python -m venv .venv
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# macOS / Linux
# source .venv/bin/activate

# 3. 依存パッケージをインストール
pip install -r requirements.txt
```

---

## 起動方法

バックエンドとフロントエンドを**別々のターミナル**で起動します。

### 1. バックエンド（FastAPI）

```bash
uvicorn sql_app.main:app --reload
```

- API: http://127.0.0.1:8000
- Swagger UI（API ドキュメント）: http://127.0.0.1:8000/docs

初回起動時に `sql_app.db`（SQLite ファイル）が自動生成されます。

### 2. フロントエンド（Streamlit）

別のターミナルで実行します。

```bash
streamlit run app.py
```

ブラウザで表示される画面から、左サイドバーで `users` → `rooms` → `bookings` の順に操作してください。

---

## API仕様

ベースURL: `http://127.0.0.1:8000`

| メソッド | パス | 説明 |
|----------|------|------|
| GET | `/users` | ユーザー一覧を取得 |
| POST | `/users` | ユーザーを登録 |
| GET | `/rooms` | 会議室一覧を取得 |
| POST | `/rooms` | 会議室を登録 |
| GET | `/bookings` | 予約一覧を取得 |
| POST | `/bookings` | 予約を登録（重複時は 404 `Already booked`） |

GET 系は `skip`（デフォルト 0）と `limit`（デフォルト 100）のクエリパラメータでページングできます。
詳細なリクエスト/レスポンス形式は Swagger UI（`/docs`）を参照してください。

---

## 補足

- 本リポジトリは学習を目的としたサンプルアプリです。
- Pydantic は v1 系（`orm_mode` を使用）を前提としています。v2 系を使う場合はスキーマの記述変更が必要です。

## ライセンス

学習用プロジェクトのため、特定のライセンスは設定していません。必要に応じて追記してください。
