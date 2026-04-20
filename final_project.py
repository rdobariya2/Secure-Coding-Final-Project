from flask import Flask, request
import sqlite3
import os

app = Flask(__name__)


app.secret_key = "12345"


@app.route('/login', methods=['GET'])
def login():
    username = request.args.get('username')
    password = request.args.get('password')

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)

    result = cursor.fetchone()
    conn.close()

    if result:
        return "Login Successful"
    else:
        return "Invalid Credentials"


@app.route('/ping', methods=['GET'])
def ping():
    ip = request.args.get('ip')

    response = os.popen(f"ping -c 1 {ip}").read()

    return f"<pre>{response}</pre>"


@app.route('/config', methods=['GET'])
def config():
    
    return {
        "database": "users.db",
        "admin_password": "admin123",  
        "secret_key": app.secret_key
    }


if __name__ == '__main__':
    app.run(debug=True) 