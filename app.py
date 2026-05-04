from flask import Flask, render_template, request
from pymongo import MongoClient

app = Flask(__name__)

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["student_db"]        # Database name
collection = db["students"]      # Collection name

@app.route('/', methods=['GET', 'POST'])
def form():
    name = None
    email = None

    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')

        # Insert into MongoDB
        if name and email:
            data = {
                "name": name,
                "email": email
            }
            collection.insert_one(data)

    return render_template('form.html', name=name, email=email)

if __name__ == '__main__':
    app.run(debug=True)