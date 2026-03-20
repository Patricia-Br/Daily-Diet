from flask import Flask

app = Flask(__name__)

meals = []


if __name__ == "__main__":
  app.run(debug=True)