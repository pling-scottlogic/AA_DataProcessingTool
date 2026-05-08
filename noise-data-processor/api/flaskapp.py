import json

from flask import Flask, send_from_directory, request
from pandas import DataFrame, ExcelWriter

app = Flask(__name__)


# Simple GET endpoint; returns JSON representation of object
@app.route("/person")
def person():
    return Person("Peter", 33).to_json()


# Downloads a .xlsx file made from a DataFrame
@app.route("/excel")
def get_excel():
    df = DataFrame([["ABC", "XYZ"]], columns=["Foo", "Bar"])
    with ExcelWriter("tmp.xlsx") as writer:
        df.to_excel(writer)

    return send_from_directory("", "tmp.xlsx")


# POST endpoint, reads body as a dict
@app.route("/post", methods=["POST"])
def post():
    print(eval(request.data)["name"])
    return request.data


# POST endpoint, parses body as object
@app.route("/post/body", methods=["POST"])
def post_with_body():
    p = Person.from_json(request.json)
    print("Name: ", p.name)
    print("Age:  ", p.age)
    return request.json


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def to_json(self):
        return json.dumps(self, default=lambda o: o.__dict__, sort_keys=True, indent=4)

    @staticmethod
    def from_json(json_dict):
        return Person(
            json_dict["name"],
            json_dict["age"]
        )


if __name__ == '__main__':
    app.run(debug=True)
