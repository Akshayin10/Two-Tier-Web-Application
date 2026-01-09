from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    db = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="NYAair_10",
        database="Two Tier"
    )
    cursor = db.cursor()
    cursor.execute("SELECT 'Hello from MySQL!'")
    result = cursor.fetchone()
    return result[0]

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
