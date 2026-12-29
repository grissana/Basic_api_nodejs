# Basic_api_nodejs

raspberry-api
โครงสร้างโปรเจกต์
raspberry-api/
├── src/
│   ├── config/
│   │   ├── env.js              # อ่านค่าจาก .env
│   │   └── db.js               # เชื่อมต่อ database local และ cloud
│   ├── middleware/
│   │   ├── apiKey.js           # ตรวจ API key
│   │   ├── securityHeaders.js
│   │   ├── rateLimiter.js      # 100 ครั้ง / 15 นาที
│   │   └── errorHandler.js
│   ├── routes/
│   │   └── apiRoutes.js        # กำหนด URL
│   ├── controllers/
│   │   └── apiController.js    # ฟังก์ชันของ API
│   └── app.js
├── server.js                   # รัน API
├── sync.js                     # sync local ↔ cloud
├── test_api.py                 # ทดสอบ API ด้วย Python
├── .env                        # ค่าลับ (ห้ามอัปขึ้น Git)
├── .env.example
├── .gitignore
└── package.json
ติดตั้ง
bash
cd ~/Downloads/raspberry-api
npm install
รันเอง (ตอนพัฒนา)

ถ้าเปิด service อยู่ ให้หยุดก่อน ไม่อย่างนั้นพอร์ตจะชนกัน

bash
sudo systemctl stop raspberry-api raspberry-sync
npm start          # API (หน้าต่างที่ 1)
npm run sync       # sync (หน้าต่างที่ 2)
Service (รันเองตอนเปิดเครื่อง)
bash
sudo systemctl start raspberry-api raspberry-sync      # เริ่ม
sudo systemctl stop raspberry-api raspberry-sync       # หยุด
sudo systemctl restart raspberry-api raspberry-sync    # หลังแก้โค้ดหรือ .env
systemctl status raspberry-api raspberry-sync --no-pager
ดู log
bash
journalctl -u raspberry-api -f
journalctl -u raspberry-sync -f
API
Method	Path	Body	API key
GET	/health	-	ไม่ใช้
GET	/api/status	-	ใช้
POST	/api/echo	{"message":"hello"}	ใช้
GET	/api/sensors	-	ใช้
POST	/api/sensors	{"value":3.5}	ใช้
GET	/api/relays	-	ใช้
POST	/api/relays	{"status":1}	ใช้
bash
KEY=$(grep '^IoT_KEYAPI=' .env | cut -d= -f2)

curl http://localhost:3001/health
curl -H "x-api-key1: $KEY" http://localhost:3001/api/sensors
curl -H "x-api-key1: $KEY" -H "Content-Type: application/json" -d '{"value":3.5}' http://localhost:3001/api/sensors
curl -H "x-api-key1: $KEY" -H "Content-Type: application/json" -d '{"status":1}' http://localhost:3001/api/relays

python3 test_api.py    # เขียนข้อมูลจริงด้วย
Database local
bash
mariadb -u iot_local -p Test_TurboBlower_SD
sql
SELECT * FROM Sensor_Status_Pj ORDER BY id DESC LIMIT 10;
SELECT * FROM Relay_Contro_Pj ORDER BY id DESC LIMIT 10;
