# 🧮 Cloud-Native Web Calculator (Docker Containerized)

![Docker](https://img.shields.io/badge/Docker-24.0+-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0.3-000000?style=for-the-badge&logo=flask&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

Proyek ini merupakan pemenuhan **Project 1 - Individual Project** untuk mata kuliah **Komputasi Paralel dan Terdistribusi (Kelas RPL)** dengan topik **Pilihan 2: Containerisasi Menggunakan Docker**.

---

## 📌 Deskripsi Proyek
Aplikasi ini adalah kalkulator interaktif modern berbasis web yang dibangun dengan arsitektur microservice (Python Flask) dan dikemas (*containerized*) menggunakan **Docker**. 

Selain antarmuka grafis yang ramah pengguna, aplikasi ini menyediakan **REST API** untuk operasi aritmatika dan endpoint **Health Check** standar *cloud-native*.

### ✨ Fitur Utama:
1. **Antarmuka Kalkulator Minimalis**: Desain terang yang bersih dan responsif (tanpa elemen yang mengganggu), mendukung klik tombol maupun input keyboard.
2. **Operasi Aritmatika**: Penjumlahan (`+`), Pengurangan (`-`), Perkalian (`×`), Pembagian (`÷`), dan Modulo (`%`) pada antarmuka web (serta perpangkatan `^` melalui API).
3. **Penanganan Error Terisolasi**: Validasi input dan proteksi *ZeroDivisionError* (pembagian dengan angka nol).
4. **REST API & Healthcheck**: Endpoint terpisah untuk kalkulasi (`/api/calculate`), riwayat (`/api/history`), dan pemantauan container (`/api/health`).
5. **Standard Cloud-Native Docker**:
   - Base image minimalis (`python:3.11-slim`)
   - Layer caching optimization
   - Healthcheck bawaan container
   - Port forwarding (`5000:5000`)

---

## 📁 Struktur Direktori
```text
kalkulator-docker/
├── app.py                  # Logika backend Flask & REST API
├── requirements.txt        # Daftar dependensi Python
├── Dockerfile              # Instruksi perakitan Docker image
├── .dockerignore           # File/folder yang diabaikan saat build
├── .gitignore              # File/folder yang diabaikan oleh Git
├── docker-compose.yml      # Konfigurasi orkestrasi Docker Compose
├── templates/
│   └── index.html          # Antarmuka web kalkulator minimalis (HTML/CSS/JS)
├── README.md               # Dokumentasi GitHub
└── LAPORAN_TUGAS.md        # Laporan lengkap untuk penilaian akademik
```

---

## 🚀 Panduan Menjalankan dengan Docker

### 1. Prasyarat
- Pastikan **Docker Desktop** sudah terpasang dan dalam status **Running**.
- Buka terminal / command prompt pada direktori proyek:
  ```bash
  cd kalkulator-docker
  ```

---

### 2. Membangun Docker Image
Jalankan perintah berikut untuk mengompilasi Dockerfile menjadi image:
```bash
docker build -t kalkulator-app:latest .
```
> **Penjelasan flag:**
> - `-t kalkulator-app:latest` : Memberi nama (*tag*) image dengan nama `kalkulator-app`.
> - `.` : Menunjukkan direktori saat ini (*build context*).

Untuk memverifikasi image telah berhasil dibuat:
```bash
docker images
```

---

### 3. Menjalankan Container
Jalankan container dari image yang baru dibuat:
```bash
docker run -d -p 5000:5000 --name kalkulator-container kalkulator-app:latest
```
> **Penjelasan flag:**
> - `-d` : Menjalankan container di latar belakang (*detached mode*).
> - `-p 5000:5000` : Memetakan port host 5000 ke port container 5000.
> - `--name kalkulator-container` : Memberikan nama spesifik pada container.

---

### 4. Mengakses Aplikasi
Buka web browser dan kunjungi:
👉 **[http://localhost:5000](http://localhost:5000)**

---

### 5. Memeriksa Status dan Log Container
- **Melihat container yang aktif:**
  ```bash
  docker ps
  ```
- **Melihat log real-time dari aplikasi di dalam container:**
  ```bash
  docker logs -f kalkulator-container
  ```

---

### 6. Alternatif: Menjalankan Menggunakan Docker Compose
Jika menggunakan Docker Compose, cukup jalankan satu perintah:
```bash
docker compose up -d
```
Dan untuk menghentikannya:
```bash
docker compose down
```

---

### 7. Menghentikan & Menghapus Container
Jika sudah selesai melakukan pengujian:
```bash
# Menghentikan container
docker stop kalkulator-container

# Menghapus container
docker rm kalkulator-container
```

---

## 🔌 Dokumentasi REST API

| Method | Endpoint | Deskripsi | Contoh Payload / Response |
| :--- | :--- | :--- | :--- |
| **POST** | `/api/calculate` | Melakukan operasi aritmatika | `{"num1": 25, "num2": 4, "operation": "*"}` |
| **GET** | `/api/history` | Mengambil daftar riwayat kalkulasi | JSON Array riwayat operasi |
| **DELETE** | `/api/history` | Menghapus seluruh riwayat | `{"success": true, "message": "Riwayat berhasil dibersihkan"}` |
| **GET** | `/api/health` | Healthcheck status container | `{"status": "healthy", "service": "kalkulator-docker"}` |

### Contoh Pengujian via cURL:
```bash
curl -X POST http://localhost:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d "{\"num1\": 10, \"num2\": 2, \"operation\": \"/\"}"
```

---

## 👨‍💻 Penulis
- **Mata Kuliah**: Komputasi Paralel dan Terdistribusi
- **Program Studi**: Ilmu Komputer
- **Peminatan**: Rekayasa Perangkat Lunak (RPL)
