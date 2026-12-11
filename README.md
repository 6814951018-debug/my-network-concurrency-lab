# แบบฝึกหัด: การประมวลผลพร้อมกันในโปรแกรมเครือข่าย (Concurrent Network Programming)

รายวิชา: การออกแบบซอฟต์แวร์เครือข่าย (Network Programming)  
จัดทำโดย: นายอัคคเดช มากพงศ์ รหัสนักศึกษา 6814951018  

---

## 📌 สรุปแบบฝึกหัด
Repository นี้จัดทำขึ้นเพื่อส่งแบบฝึกหัดเรื่อง Concurrency ในเครือข่ายคอมพิวเตอร์ ประกอบไปด้วย 3 ส่วนหลักคือ:
1. **Multithreading** - การดาวน์โหลดข้อมูลพร้อมกันด้วยการแบ่ง Thread
2. **Asynchronous Programming** - การใช้ `asyncio` และ `aiohttp` เพื่อดึงข้อมูลแบบไม่บล็อกการทำงาน (Non-blocking I/O)
3. **Docker Server Concurrency** - จำลองเว็บเซิร์ฟเวอร์ด้วย Flask และทดสอบการรับ Request พร้อมกันจากผู้ใช้งาน 5 คน (25 Requests) โดยใช้ `threading.Lock()` ป้องกัน Race Condition ในการเขียนไฟล์ `log.txt`

---

## 📁 โครงสร้างโปรเจกต์
- [📁 Multithreading](./Multithreading) : บรรจุไฟล์ซอร์สโค้ดและรูปภาพของแบบฝึกหัดที่ 1
- [📁 Asynchronous](./Asynchronous) : บรรจุไฟล์ซอร์สโค้ดและรูปภาพของแบบฝึกหัดที่ 2
- [📁 Docker_Server](./Docker_Server) : บรรจุโค้ดเซิร์ฟเวอร์ Flask, Dockerfile และสคริปต์จำลองผู้ใช้งาน (แบบฝึกหัดที่ 3)

---

## ⚙️ วิธีการทดสอบและรันโปรแกรม

### 1. การติดตั้งไลบรารีที่จำเป็น
```bash
# ติดตั้งสำหรับทดสอบ Multithreading
pip install requests

# ติดตั้งสำหรับทดสอบ Asynchronous
pip install aiohttp

# ติดตั้งสำหรับทดสอบ Docker_Server
pip install -r Docker_Server/requirements.txt