"""
Aplikasi Web Kalkulator Sederhana (Cloud-Native Docker)
Mata Kuliah: Komputasi Paralel dan Terdistribusi
Program Studi: Ilmu Komputer - Kelas RPL
"""

from flask import Flask, render_template, request, jsonify, Response, make_response
from datetime import datetime
import os
import socket

app = Flask(__name__)
app.config['TEMPLATES_AUTO_RELOAD'] = True
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

# Riwayat perhitungan sementara di memori (in-memory history)
calculation_history = []

def perform_calculation(num1: float, num2: float, op: str):
    """Fungsi logika operasi aritmatika"""
    if op == '+':
        return num1 + num2
    elif op == '-':
        return num1 - num2
    elif op == '*' or op == 'x':
        return num1 * num2
    elif op == '/':
        if num2 == 0:
            raise ZeroDivisionError("Tidak dapat membagi dengan angka nol (0)!")
        return num1 / num2
    elif op == '%':
        if num2 == 0:
            raise ZeroDivisionError("Modulus dengan nol tidak terdefinisi!")
        return num1 % num2
    elif op == '^' or op == '**':
        return num1 ** num2
    else:
        raise ValueError(f"Operasi '{op}' tidak didukung.")

@app.route('/')
def index():
    """Halaman utama antarmuka kalkulator"""
    container_id = socket.gethostname()
    resp = make_response(render_template('index.html', container_id=container_id))
    resp.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    return resp

@app.route('/sw.js')
def clear_old_service_worker():
    """Hapus Service Worker lama (jika ada bekas aplikasi lain di port yang sama)"""
    js = """
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', async () => {
    const keys = await caches.keys();
    await Promise.all(keys.map(k => caches.delete(k)));
    await self.registration.unregister();
    const clients = await self.clients.matchAll();
    clients.forEach(client => client.navigate(client.url));
});
"""
    resp = Response(js, mimetype='application/javascript')
    resp.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    return resp

@app.route('/api/calculate', methods=['POST'])
def calculate():
    """API endpoint untuk memproses perhitungan aritmatika"""
    data = request.get_json(silent=True) or request.form

    if not data:
        return jsonify({
            'success': False,
            'error': 'Data request tidak ditemukan atau format bukan JSON'
        }), 400

    try:
        raw_num1 = data.get('num1')
        raw_num2 = data.get('num2')
        operation = data.get('operation')

        if raw_num1 is None or raw_num2 is None or not operation:
            return jsonify({
                'success': False,
                'error': 'Parameter num1, num2, dan operation wajib diisi'
            }), 400

        num1 = float(raw_num1)
        num2 = float(raw_num2)
        result = perform_calculation(num1, num2, operation)

        # Bulatkan jika angka bulat untuk kerapian tampilan
        formatted_result = int(result) if result.is_integer() else round(result, 6)

        history_item = {
            'id': len(calculation_history) + 1,
            'num1': int(num1) if num1.is_integer() else num1,
            'operation': operation,
            'num2': int(num2) if num2.is_integer() else num2,
            'result': formatted_result,
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'host': socket.gethostname()
        }

        # Simpan ke riwayat (maksimal 20 riwayat terakhir)
        calculation_history.insert(0, history_item)
        if len(calculation_history) > 20:
            calculation_history.pop()

        return jsonify({
            'success': True,
            'result': formatted_result,
            'expression': f"{history_item['num1']} {operation} {history_item['num2']} = {formatted_result}",
            'data': history_item
        })

    except ZeroDivisionError as zde:
        return jsonify({
            'success': False,
            'error': str(zde)
        }), 400
    except ValueError as ve:
        return jsonify({
            'success': False,
            'error': str(ve)
        }), 400
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f"Terjadi kesalahan server: {str(e)}"
        }), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """Mendapatkan riwayat perhitungan"""
    return jsonify({
        'success': True,
        'count': len(calculation_history),
        'history': calculation_history
    })

@app.route('/api/history', methods=['DELETE'])
def clear_history():
    """Menghapus riwayat perhitungan"""
    calculation_history.clear()
    return jsonify({
        'success': True,
        'message': 'Riwayat berhasil dibersihkan'
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Endpoint Health Check standar Cloud-Native / Container"""
    return jsonify({
        'status': 'healthy',
        'service': 'kalkulator-docker',
        'container_id': socket.gethostname(),
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    # Jalankan server pada 0.0.0.0 agar dapat diakses dari luar container Docker
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
