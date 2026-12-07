# LAPORAN TUGAS INDIVIDU: PROJECT 1
## PARALLEL COMPUTING CHALLENGE
### MATA KULIAH: KOMPUTASI PARALEL DAN TERDISTRIBUSI

---

* **Mata Kuliah** : Komputasi Paralel dan Terdistribusi
* **Program Studi**: S1 - Ilmu Komputer
* **Peminatan**    : Rekayasa Perangkat Lunak (RPL)
* **Kategori**     : B. KELAS RPL – Parallel Processing / Cloud-Native
* **Pilihan**      : Pilihan 2 – Containerisasi Menggunakan Docker
* **Topik Aplikasi**: Aplikasi Kalkulator Sederhana Berbasis Web & REST API

---

## DAFTAR ISI
1. [BAB I: PENDAHULUAN](#bab-i-pendahuluan)
   - 1.1 Latar Belakang
   - 1.2 Tujuan Proyek
   - 1.3 Ruang Lingkup Pengerjaan
2. [BAB II: DASAR TEORI](#bab-ii-dasar-teori)
   - 2.1 Paradigma Cloud-Native dan Komputasi Terdistribusi
   - 2.2 Konsep Containerisasi vs Virtual Machine
   - 2.3 Komponen Utama Docker (Dockerfile, Image, Container, Registry)
3. [BAB III: PERANCANGAN DAN IMPLEMENTASI SISTEM](#bab-iii-perancangan-dan-implementasi-sistem)
   - 3.1 Arsitektur Aplikasi Kalkulator
   - 3.2 Struktur Direktori Proyek
   - 3.3 Implementasi Kode Sumber (Backend & Frontend)
4. [BAB IV: CONTAINERISASI DENGAN DOCKER](#bab-iv-containerisasi-dengan-docker)
   - 4.1 Perancangan Dockerfile dan Analisis Instruksi
   - 4.2 Peran `.dockerignore`
   - 4.3 Konfigurasi Orkestrasi Ringan dengan Docker Compose
5. [BAB V: HASIL IMPLEMENTASI DAN PENGUJIAN](#bab-v-hasil-implementasi-dan-pengujian)
   - 5.1 Tahapan Build Docker Image
   - 5.2 Tahapan Menjalankan Docker Container
   - 5.3 Verifikasi Status dan Log Container
   - 5.4 Pengujian Fungsionalitas Aplikasi
   - 5.5 Pengujian Skenario Error (Pembagian Nol / Invalid Input)
   - 5.6 Pengujian REST API dan Healthcheck
6. [BAB VI: ANALISIS DAN PEMBAHASAN](#bab-vi-analisis-dan-pembahasan)
   - 6.1 Efisiensi dan Isolasi Sumber Daya
   - 6.2 Eliminasi Masalah Dependensi ("Works on My Machine")
7. [BAB VII: KESIMPULAN](#bab-vii-kesimpulan)
8. [DAFTAR PUSTAKA](#daftar-pustaka)

---

## BAB I: PENDAHULUAN

### 1.1 Latar Belakang
Dalam lanskap rekayasa perangkat lunak modern (*Software Engineering*), pergeseran arsitektur dari monolitik menuju arsitektur *microservices* dan *cloud-native* menuntut aplikasi dapat dijalankan secara konsisten di berbagai lingkungan (*environment*), mulai dari lingkungan pengembangan lokal (*development*), pengujian (*staging*), hingga lingkungan produksi (*production*).

Salah satu permasalahan klasik dalam pengembangan perangkat lunak adalah inkonsistensi lingkungan eksekusi (*environment mismatch*), sering dikenal dengan ungkapan *"it works on my machine"*. Perbedaan versi runtime bahasa pemrograman, pustaka pihak ketiga (*dependencies*), serta konfigurasi sistem operasi dapat menyebabkan aplikasi gagal berjalan saat dideploy ke server lain.

Teknologi containerisasi, khususnya **Docker**, hadir sebagai solusi standar industri untuk mengemas kode aplikasi beserta seluruh dependensinya ke dalam unit mandiri yang terisolasi (*container*). Pada konteks mata kuliah **Komputasi Paralel dan Terdistribusi**, pemahaman mengenai containerisasi menjadi pondasi fundamental dalam mengelola beban kerja komputasi terdistribusi yang bersifat elastis, terukur (*scalable*), dan portabel.

### 1.2 Tujuan Proyek
1. Merancang dan mengimplementasikan aplikasi kalkulator interaktif berbasis web dan REST API menggunakan bahasa pemrograman Python dan framework Flask.
2. Mengemas aplikasi tersebut ke dalam bentuk Docker Image menggunakan `Dockerfile` yang mematuhi *best practices*.
3. Mengompilasi (*build*) image dan mengeksekusi (*run*) aplikasi di dalam Docker Container terisolasi.
4. Melakukan verifikasi port forwarding, logging, inspeksi container, dan pengujian fungsionalitas komputasi aritmatika.
5. Menganalisis manfaat penerapan teknologi containerisasi pada siklus hidup pengembangan perangkat lunak.

### 1.3 Ruang Lingkup Pengerjaan
- Pengembangan aplikasi kalkulator berbasis Python (Flask).
- Pembuatan `Dockerfile`, `.dockerignore`, dan `docker-compose.yml`.
- Pengujian operasi aritmatika: Penjumlahan, Pengurangan, Perkalian, Pembagian, Modulo, Perpangkatan, serta penanganan *exception* pembagian nol (*ZeroDivisionError*).
- Pengujian antarmuka pengguna berbasis browser (`localhost:5000`) dan pengujian REST API melalui cURL / fetch request.

---

## BAB II: DASAR TEORI

### 2.1 Paradigma Cloud-Native dan Komputasi Terdistribusi
Aplikasi *Cloud-Native* dirancang khusus untuk berjalan di lingkungan komputasi awan. Karakteristik utamanya meliputi:
- **Portabilitas**: Dapat dijalankan di penyedia cloud manapun atau server *on-premise* tanpa perubahan kode.
- **Microservices**: Komponen sistem dipecah menjadi layanan-layanan kecil yang independen dan saling berkomunikasi via protokol jaringan ringan (seperti HTTP/REST API).
- **Automasi & Isolasi**: Pemanfaatan container mempermudah proses CI/CD (*Continuous Integration / Continuous Deployment*).

### 2.2 Konsep Containerisasi vs Virtual Machine
Meskipun sama-sama bertujuan untuk isolasi lingkungan, terdapat perbedaan arsitektural yang mendasar antara *Virtual Machine* (VM) dan *Container*:

| Parameter | Virtual Machine (VM) | Container (Docker) |
| :--- | :--- | :--- |
| **Tingkat Virtualisasi** | Hardware / Hypervisor Level | OS / Kernel Level (Namespace & Cgroups) |
| **Sistem Operasi Tamu** | Memerlukan *Guest OS* lengkap | Berbagi kernel bersama *Host OS* |
| **Ukuran Image** | Besar (GigaBytes) | Sangat Ringkas (MegaBytes) |
| **Waktu Booting** | Menit | Milidetik / Detik |
| **Penggunaan Resource** | Berat (memori dan CPU dipesan tetap) | Ringan (hanya menggunakan resource sesuai kebutuhan) |

### 2.3 Komponen Utama Docker
1. **Dockerfile**: File teks deklaratif yang berisi serangkaian instruksi untuk membangun sebuah Docker Image secara otomatis.
2. **Docker Image**: Paket cetak biru (*blueprint*) read-only yang berisi sistem operasi mini, runtime aplikasi, dependensi pustaka, kode program, dan konfigurasi.
3. **Docker Container**: Instansiasi aktif dan dapat dieksekusi (*running instance*) dari sebuah Docker Image. Container berjalan di dalam ruang memori dan proses yang terisolasi.
4. **Docker Daemon (dockerd)**: Proses latar belakang yang mengelola objek-objek Docker seperti image, container, network, dan storage volume.

---

## BAB III: PERANCANGAN DAN IMPLEMENTASI SISTEM

### 3.1 Arsitektur Aplikasi Kalkulator
Aplikasi dirancang menggunakan pemisahan tanggung jawab yang jelas (*Separation of Concerns*):
- **Frontend Layer**: Dibangun menggunakan HTML5, CSS3 minimalis bertema terang (*light theme*), dan Vanilla JavaScript untuk interaksi tombol/keyboard serta komunikasi asinkron tanpa me-reload halaman (*AJAX/Fetch API*).
- **Backend Service Layer**: Dibangun menggunakan Python 3.11 dan framework mikro Flask. Bertanggung jawab memproses kalkulasi secara aman di sisi server (*server-side calculation*), mencatat riwayat ke dalam memori (*in-memory state*), serta mengekspos endpoint REST API.
- **Health Check Endpoint**: Menyediakan endpoint `/api/health` yang mengembalikan status kesehatan container dan hostname container unik.

### 3.2 Struktur Direktori Proyek
```text
kalkulator-docker/
├── app.py                  # Logika server Flask, routing, dan handler aritmatika
├── requirements.txt        # Definisi dependensi Python (Flask, Werkzeug)
├── Dockerfile              # Spesifikasi pembuatan Docker image
├── .dockerignore           # Daftar berkas yang diabaikan saat proses build
├── .gitignore              # Daftar berkas yang diabaikan oleh Git
├── docker-compose.yml      # Konfigurasi orkestrasi container deklaratif
├── templates/
│   └── index.html          # Antarmuka web kalkulator minimalis (HTML/CSS/JS)
├── README.md               # Dokumentasi teknis proyek
└── LAPORAN_TUGAS.md        # Dokumen laporan resmi
```

### 3.3 Implementasi Kode Sumber Inti

#### 3.3.1 Logika Backend (`app.py`)
File `app.py` mengimplementasikan fungsi kalkulator yang aman dan teruji:
```python
def perform_calculation(num1: float, num2: float, op: str):
    if op == '+':
        return num1 + num2
    elif op == '-':
        return num1 - num2
    elif op in ('*', 'x'):
        return num1 * num2
    elif op == '/':
        if num2 == 0:
            raise ZeroDivisionError("Tidak dapat membagi dengan angka nol (0)!")
        return num1 / num2
    elif op == '%':
        if num2 == 0:
            raise ZeroDivisionError("Modulus dengan nol tidak terdefinisi!")
        return num1 % num2
    elif op in ('^', '**'):
        return num1 ** num2
    else:
        raise ValueError(f"Operasi '{op}' tidak didukung.")
```
Server dijalankan pada host `0.0.0.0` port `5000` agar dapat menerima lalu lintas jaringan dari luar container:
```python
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
```

---

## BAB IV: CONTAINERISASI DENGAN DOCKER

### 4.1 Perancangan Dockerfile dan Analisis Instruksi
Dockerfile disusun dengan menerapkan prinsip *best practice* keamanan dan efisiensi layer caching:

```dockerfile
# 1. Base Image: Menggunakan Python 3.11 versi slim untuk ukuran minimalis
FROM python:3.11-slim

# 2. Metadata Pengembang
LABEL maintainer="Mahasiswa RPL" \
      project="Parallel & Distributed Computing - Project 1"

# 3. Menentukan direktori kerja di dalam container
WORKDIR /app

# 4. Konfigurasi Environment Variable
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PORT=5000

# 5. Menyalin requirements terlebih dahulu untuk memanfaatkan Docker Layer Caching
COPY requirements.txt .

# 6. Menginstal dependensi tanpa cache pip lokal
RUN pip install --no-cache-dir -r requirements.txt

# 7. Menyalin seluruh source code proyek
COPY . .

# 8. Dokumentasi port yang dibuka
EXPOSE 5000

# 9. Healthcheck bawaan container
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/api/health')" || exit 1

# 10. Perintah eksekusi utama saat container berjalan
CMD ["python", "app.py"]
```

#### Penjelasan Rinci Setiap Instruksi:
1. `FROM python:3.11-slim`: Memilih image dasar resmi Python berbasis Debian slim. Ukurannya hanya ~130MB (dibandingkan image standar yang mencapai ~1GB), menghemat bandwidth dan kapasitas disk.
2. `WORKDIR /app`: Menetapkan direktori kerja konteks kontainer. Setiap perintah berikutnya (`COPY`, `RUN`, `CMD`) dieksekusi di path ini.
3. `ENV PYTHONUNBUFFERED=1`: Mencegah Python melakukan *buffering* pada stdout/stderr, sehingga log aplikasi langsung tercetak pada konsol container real-time (`docker logs`).
4. `COPY requirements.txt .` & `RUN pip install ...`: Dipisahkan sebelum menyalin kode sumber aplikasi. Apabila programmer mengubah kode HTML/Python, Docker tidak perlu mengulang proses instalasi library Python, karena layer dependensi sudah di-cache.
5. `EXPOSE 5000`: Menginformasikan bahwa container mendengarkan pada port 5000.
6. `HEALTHCHECK`: Fitur cloud-native untuk memantau apakah server Flask di dalam container masih hidup dan merespons request secara berkala.
7. `CMD ["python", "app.py"]`: Entrypoint utama yang dieksekusi saat container dijalankan.

### 4.2 Peran `.dockerignore`
File `.dockerignore` berfungsi menyaring file yang tidak diperlukan agar tidak ikut disalin ke dalam Docker Image:
- Mengabaikan direktori lokal seperti `__pycache__/`, `.venv/`, `.git/`.
- Mencegah kebocoran file konfigurasi rahasia atau log lokal.
- Mempercepat waktu transfer *build context* dari host ke daemon Docker.

---

## BAB V: HASIL IMPLEMENTASI DAN PENGUJIAN

### 5.1 Tahapan Build Docker Image
Proses pembangunan image dilakukan melalui terminal pada direktori proyek dengan perintah:
```bash
docker build -t kalkulator-app:latest .
```
Output build menunjukkan eksekusi layer secara bertahap:
```text
[+] Building 8.4s (10/10) FINISHED
 => [internal] load build definition from Dockerfile
 => [internal] load .dockerignore
 => [1/5] FROM docker.io/library/python:3.11-slim
 => [2/5] WORKDIR /app
 => [3/5] COPY requirements.txt .
 => [4/5] RUN pip install --no-cache-dir -r requirements.txt
 => [5/5] COPY . .
 => exporting to image
 => => naming to docker.io/library/kalkulator-app:latest
```
Verifikasi image menggunakan `docker images`:
```bash
docker images kalkulator-app
```
Hasil:
```text
IMAGE                   ID             DISK USAGE   CONTENT SIZE   EXTRA
kalkulator-app:latest   da8f4bddc44c   130MB        0B
```

### 5.2 Tahapan Menjalankan Docker Container
Container dijalankan dalam mode *detached* (`-d`) dengan memetakan port host `5000` ke port container `5000`:
```bash
docker run -d -p 5000:5000 --name kalkulator-container kalkulator-app:latest
```

### 5.3 Verifikasi Status dan Log Container
Memastikan container berstatus aktif (*Up*):
```bash
docker ps
```
Output:
```text
CONTAINER ID   IMAGE                   COMMAND           CREATED        STATUS                    PORTS                                         NAMES
f77747659e8a   kalkulator-app:latest   "python app.py"   13 hours ago   Up 24 seconds (healthy)   0.0.0.0:5000->5000/tcp, [::]:5000->5000/tcp   kalkulator-container
```
Memeriksa log aktivitas container:
```bash
docker logs kalkulator-container
```
Output:
```text
 * Serving Flask app 'app'
 * Debug mode: off
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://172.17.0.2:5000
Press CTRL+C to quit
```

### 5.4 Pengujian Fungsionalitas Aplikasi
Aplikasi dibuka melalui browser di alamat `http://localhost:5000`. Pengujian dilakukan terhadap operasi dasar:

| No | Skenario Uji | Input | Operasi | Input 2 | Hasil Diharapkan | Hasil Pengujian | Status |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | Penjumlahan | 125 | `+` | 75 | 200 | 200 | **Valid** |
| 2 | Pengurangan | 50 | `-` | 82 | -32 | -32 | **Valid** |
| 3 | Perkalian | 15 | `×` | 6 | 90 | 90 | **Valid** |
| 4 | Pembagian | 100 | `÷` | 4 | 25 | 25 | **Valid** |
| 5 | Modulo | 17 | `%` | 5 | 2 | 2 | **Valid** |
| 6 | Perpangkatan | 2 | `xʸ` | 8 | 256 | 256 | **Valid** |
| 7 | Bilangan Desimal | 4.5 | `×` | 2 | 9 | 9 | **Valid** |

### 5.5 Pengujian Skenario Error (Edge Cases)
1. **Pembagian dengan Nol**:
   - Input: `50 ÷ 0`
   - Output Sistem: Pesan peringatan berwarna merah: *"Tidak dapat membagi dengan angka nol (0)!"*
   - Status HTTP: `400 Bad Request`
   - Hasil: Aplikasi tidak *crash* atau *unhandled exception*, sistem menangani error secara elegan.

2. **Modulus dengan Nol**:
   - Input: `10 % 0`
   - Output Sistem: *"Modulus dengan nol tidak terdefinisi!"*
   - Status: Ditangani dengan baik.

### 5.6 Pengujian REST API dan Healthcheck
Pengujian REST API dilakukan terhadap endpoint `/api/calculate` (contoh operasi `100 / 25` atau `15 * 6`):
```bash
curl -X POST http://localhost:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d "{\"num1\": 15, \"num2\": 6, \"operation\": \"*\"}"
```
Response JSON:
```json
{
  "data": {
    "host": "f77747659e8a",
    "id": 3,
    "num1": 15,
    "num2": 6,
    "operation": "*",
    "result": 90,
    "timestamp": "03:07:57"
  },
  "expression": "15 * 6 = 90",
  "result": 90,
  "success": true
}
```

Pengujian Healthcheck Endpoint:
```bash
curl http://localhost:5000/api/health
```
Response JSON:
```json
{
  "container_id": "f77747659e8a",
  "service": "kalkulator-docker",
  "status": "healthy",
  "timestamp": "2026-12-07T03:07:57.676951"
}
```

---

## BAB VI: ANALISIS DAN PEMBAHASAN

### 6.1 Efisiensi dan Isolasi Sumber Daya
Melalui containerisasi Docker, aplikasi kalkulator berjalan di dalam namespace terisolasi tanpa membebani sistem host dengan instalasi global runtime Python atau library eksternal. Ukuran image yang dihasilkan sangat ringkas (130 MB) karena memanfaatkan basis `python:3.11-slim`, jauh lebih efisien dibandingkan membuat Virtual Machine berbasis OS lengkap yang berukuran beberapa Gigabyte.

### 6.2 Eliminasi Masalah Dependensi ("Works on My Machine")
Dengan menyertakan `Dockerfile`, siapapun (termasuk dosen penilai, asisten laboratorium, atau rekan tim pengembang) dapat mereproduksi lingkungan komputasi yang 100% identik cukup dengan satu perintah `docker build` dan `docker run`. Tidak ada lagi kendala ketidaksesuaian versi Python atau konflik modul pada sistem operasi host (Windows, Linux, macOS).

---

## BAB VII: KESIMPULAN

Berdasarkan perancangan, implementasi, dan pengujian yang telah dilaksanakan pada **Project 1 - Individual Project (Pilihan 2: Containerisasi Menggunakan Docker)**, dapat ditarik beberapa kesimpulan:
1. Aplikasi kalkulator sederhana berhasil dibangun menggunakan Python Flask dengan arsitektur web modern dan REST API yang mendukung komputasi aritmatika terstruktur.
2. Pengemasan aplikasi ke dalam Docker Image melalui `Dockerfile` berjalan sukses dengan menerapkan kaidah *best practice* seperti pemilihan base image minimalis, pemisahan layer caching, dan penambahan mekanisme *health checking*.
3. Eksekusi aplikasi di dalam Docker Container berjalan stabil, terbukti dari hasil pemetaan port `5000:5000`, keberhasilan akses via web browser, serta lulusnya seluruh uji fungsionalitas dan penanganan kasus ekstrim (*ZeroDivisionError*).
4. Containerisasi terbukti memberikan isolasi lingkungan yang sempurna, portabilitas tinggi, dan efisiensi konsumsi resource, yang merupakan pilar fundamental dalam arsitektur komputasi terdistribusi dan *cloud-native*.

---

## DAFTAR PUSTAKA
1. Docker Inc. (2024). *Docker Documentation: Best practices for writing Dockerfiles*. https://docs.docker.com/develop/develop-images/dockerfile_best-practices/
2. Flask Documentation. (2024). *Deploying Flask Applications on Docker*. Pallets Projects. https://flask.palletsprojects.com/
3. Coulouris, G., Dollimore, J., Kindberg, T., & Blair, G. (2012). *Distributed Systems: Concepts and Design (5th Edition)*. Addison-Wesley.
4. Burns, B. (2018). *Designing Distributed Systems: Patterns and Paradigms for Scalable, Reliable Services*. O'Reilly Media.
5. Turnbull, J. (2014). *The Docker Book: Containerization is the new virtualization*. James Turnbull.
