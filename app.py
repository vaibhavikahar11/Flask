from flask import Flask

app=Flask(__name__)

@app.route("/")
def welcome():
    return "welcome to thsi Flask Course. This is new to beginners.while i am waiting for this oppurtunity to take place .Hello myself Vaibhavi."


@app.route("/index")
def index():
    return "welcome to the generatoion"


if __name__=='__main__':
    app.run(debug=True)