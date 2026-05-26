from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/generate_profile', methods=['POST'])
def generate_profile():

    data = request.json

    name = data.get('name')
    bio = data