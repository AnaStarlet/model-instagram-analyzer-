import json
import sqlite3
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")

def load():
    rows = []

    for file in DATA_DIR.glob("*.json"):
        with open(file, encoding='utf-8') as f:
            data = json.load(f)

            if isinstance(data, list):
                for i in data:
                    if 'text' in i:
                        rows.append({'comment_text': i['text']})

    return pd.DataFrame(rows)


def create_db():
    df = load()

    conn = sqlite3.connect('database/instagram_data.db')
    df.to_sql('comments', conn, if_exists='replace', index=False)
    conn.close()


if __name__ == "__main__":
    create_db()