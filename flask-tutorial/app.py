import os
from flask import Flask, request, render_template, redirect, url_for
from datetime import datetime
from dotenv import load_dotenv
import pymongo

load_dotenv()
Mongo_URI = os.getenv('MONGO_URI')
client = pymongo.MongoClient(Mongo_URI)
db = client.test
collection = db.users
app = Flask(__name__)


@app.route('/')
def home():
    current_time = datetime.now()

    return render_template(
        'index.html',
        current_time=current_time
    )


@app.route('/submit', methods=['POST'])
def submit():

    username = request.form.get('username')
    email = request.form.get('email')

    collection.insert_one({
        'username': username,
        'email': email
    })

    return redirect(
        url_for('success', username=username, email=email)
    )


@app.route('/success')
def success():

    username = request.args.get('username')
    email = request.args.get('email')

    return render_template(
        'success.html',
        username=username, 
           email=email
    )


if __name__ == '__main__':
    app.run(debug=True, load_dotenv=False)