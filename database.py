import sqlite3

DB_NAME = 'market_sentiment.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sentiment_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            account TEXT,
            tweet_text TEXT,
            sentiment_score REAL,
            asset_price REAL,
            signal TEXT
        )
    ''')
    conn.commit()
    conn.close()

def log_data(account, text, score, price, signal):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO sentiment_log (account, tweet_text, sentiment_score, asset_price, signal)
        VALUES (?, ?, ?, ?, ?)
    ''', (account, text, score, price, signal))
    conn.commit()
    conn.close()