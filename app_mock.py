"""
SampahPedia Backend — Flask (Mock Version Tanpa TensorFlow)
Versi ini dibuat agar Anda tetap bisa mengetes sistem (frontend dan backend) 
meskipun penyimpanan komputer sedang penuh dan TensorFlow tidak bisa diinstal.
"""

import os
import logging
from flask import Flask, request, jsonify, send_from_directory
import random
import time

logging.getLogger('werkzeug').setLevel(logging.WARNING)

# ===== CONFIG =====
CLASS_NAMES = ['kardus', 'logam', 'plastik', 'kaca']
PORT = int(os.environ.get('PORT', 7860))

# ===== APP SETUP =====
app = Flask(__name__, static_folder='frontend', static_url_path='')

print("\n[SampahPedia] Memulai Mode Simulasi (Mock AI)...")
print("[OK] Sistem berjalan tanpa TensorFlow karena memori penuh.")
print(f"   Output kelas: {len(CLASS_NAMES)} ({', '.join(CLASS_NAMES)})")
print()

# ===== STATIC FILE ROUTES =====
@app.route('/')
def index():
    return send_from_directory('frontend', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('frontend', path)

# ===== PREDICTION API (SIMULASI) =====
@app.route('/api/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'Tidak ada file yang diunggah'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'Nama file kosong'}), 400

    try:
        # Simulasi waktu tunggu pemrosesan AI (1 detik)
        time.sleep(1)

        # Memilih prediksi secara acak untuk simulasi
        class_idx = random.randint(0, len(CLASS_NAMES) - 1)
        confidence = random.uniform(85.0, 99.9)

        # Response simulasi
        return jsonify({
            'category': CLASS_NAMES[class_idx],
            'confidence': round(confidence, 1),
            'all_predictions': {
                name: round(random.uniform(0.1, 10.0) if i != class_idx else confidence, 1)
                for i, name in enumerate(CLASS_NAMES)
            }
        })

    except Exception as e:
        print(f"[ERROR] Prediction error: {e}")
        return jsonify({'error': str(e)}), 500

# ===== RUN =====
if __name__ == '__main__':
    print(f"[START] Server Simulasi berjalan di http://localhost:{PORT}")
    print(f"   Buka URL tersebut di browser Anda\n")
    app.run(debug=False, port=PORT, host='0.0.0.0')
