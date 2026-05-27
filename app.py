from flask import Flask, request
import json

data = [
    {"kode": 1, "nama": "Jakarta"},
    {"kode": 2, "nama": "Bandung"}
]

app = Flask(__name__)

@app.get("/data")
def get_data():
    return json.dumps(data)

@app.get("/data/<kode>")
def get_data_by_kode(kode):
    filtering = lambda x: x["kode"] == int(kode)
    result = list(filter(filtering, data))
    if not result:
        return "Not Found", 404
    else:
        return json.dumps(result.pop(0))

@app.delete("/data/<kode>")
def delete_data(kode):
    global data
    filtering = lambda x: x["kode"] != int(kode)
    data = list(filter(filtering, data))
    return 'OK'

@app.post("/data")
def post_data():
    content = request.get_json()
    filtering = lambda x: x["kode"] == content["kode"]
    result = list(filter(filtering, data))
    if not result:
        data.append(content)
        return 'OK'
    else:
        return 'Fail'
