from flask import Flask, request
import os
import pymongo
from dotenv import load_dotenv
import certifi

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

client = pymongo.MongoClient(MONGO_URI, tls=True, tlsCAFile=certifi.where())

db = client["test"]

collection = db["Flask_tutorial"]

app = Flask(__name__)


@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.json)

    collection.insert_one(form_data)
    
    
    return "form submitted successfully!"

@app.route('/view')
def view():
    data = collection.find()
    data = list(data)
    for item in data:
        print(item)
        del item['_id']  # Remove the MongoDB-generated ID for cleaner display
    data = {
        "data": data
    }
    return data
if __name__ == '__main__':
    app.run(host='0.0.0.0',port=9000,debug=True)

