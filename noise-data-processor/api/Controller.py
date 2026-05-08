import os

from flask import Flask, send_from_directory, request
from TemplateGenerationService import TemplateGenerationService

app = Flask(__name__)
__service = TemplateGenerationService()


@app.route("/template")
def getTemplate():
    headers = request.args.get("headers")
    data = request.args.get("data")
    file = __service.getTemplate(headers, data)
    return send_from_directory("", file)


if __name__ == '__main__':
    app.run(debug=True)
