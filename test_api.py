import requests

BASE_URL = "http://localhost:3001/api"
API_KEY = "61e234454063650ce28a9f1b9cfd88250a25d1e8c727b5b963e45cd88962f890"
HEADERS = {"x-api-key1": API_KEY.encode("utf-8")}


def call(method, path, data=None):
    try:
        res = requests.request(method, BASE_URL + path, headers=HEADERS, json=data, timeout=10)
        print(method, path, "->", res.status_code, res.json())
    except (requests.RequestException, ValueError) as e:
        print(method, path, "ผิดพลาด:", e)


# อ่านข้อมูล
call("GET", "/status")
call("GET", "/sensors")
call("GET", "/relays")

# ส่งข้อมูล
call("POST", "/echo", {"message": "hello"})
call("POST", "/sensors", {"value": 33.5})   # บันทึกค่า sensor
call("POST", "/relays", {"status": 0})     # 1 = เปิด, 0 = ปิด