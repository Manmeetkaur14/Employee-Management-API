from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def home():
    conn = mysql.connector.connect(
        host="mysql",
        user="admin",
        password="admin123",
        database="employees"
    )

    return "Connected to MySQL Successfully"

app.run(host="0.0.0.0", port=5000)
