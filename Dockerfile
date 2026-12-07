# ==============================================================================
# Dockerfile: Aplikasi Web Kalkulator Sederhana
# Mata Kuliah: Komputasi Paralel dan Terdistribusi
# Program Studi: Ilmu Komputer - Kelas RPL (Cloud-Native Containerization)
# ==============================================================================

# 1. Gunakan base image resmi Python versi slim yang ringan dan aman
FROM python:3.11-slim

# 2. Metadata informasi pengembang
LABEL maintainer="Mahasiswa RPL" \
      project="Parallel & Distributed Computing - Project 1" \
      description="Containerized Web Calculator using Docker"

# 3. Tentukan direktori kerja di dalam container
WORKDIR /app

# 4. Atur environment variable Python
# - PYTHONUNBUFFERED=1: Memastikan output log langsung dicetak ke konsol tanpa buffer
# - PYTHONDONTWRITEBYTECODE=1: Mencegah pembuatan file .pyc
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PORT=5000

# 5. Salin file dependensi terlebih dahulu (mengoptimalkan Docker layer caching)
COPY requirements.txt .

# 6. Install dependensi Python tanpa menyimpan cache pip agar image tetap ramping
RUN pip install --no-cache-dir -r requirements.txt

# 7. Salin seluruh kode program aplikasi ke dalam container
COPY . .

# 8. Buka port 5000 untuk komunikasi jaringan container
EXPOSE 5000

# 9. Healthcheck untuk memantau status kontainer secara otomatis
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/api/health')" || exit 1

# 10. Perintah utama untuk menjalankan aplikasi saat container dihidupkan
CMD ["python", "app.py"]
