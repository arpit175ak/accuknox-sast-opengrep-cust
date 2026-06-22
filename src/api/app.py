import sqlite3
import subprocess
from flask import Flask, request, redirect

app = Flask(__name__)

@app.route("/login")
def login():
    username = request.args.get("username")
    password = request.args.get("password")

    conn = sqlite3.connect("customers.db")
    cursor = conn.cursor()

    query = "SELECT * FROM customers WHERE username = '%s' AND password = '%s'" % (username, password)
    cursor.execute(query)

    return "Login processed"

@app.route("/network-check")
def network_check():
    host = request.args.get("host")
    output = subprocess.check_output("ping -c 1 " + host, shell=True)
    return output

@app.route("/download")
def download_file():
    file_path = request.args.get("file")
    with open(file_path, "r") as f:
        return f.read()

@app.route("/redirect")
def redirect_user():
    target = request.args.get("url")
    return redirect(target)

if __name__ == "__main__":
    app.run(debug=True)
