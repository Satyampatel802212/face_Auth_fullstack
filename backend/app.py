from flask import Flask, request, jsonify, send_from_directory
import pickle, numpy as np
from db_config import get_connection
from utils import b64_to_rgb, get_face_encoding_from_bgr
import os

app = Flask(__name__, static_folder='../frontend', static_url_path='/static')

THRESHOLD = float(os.environ.get('THRESHOLD', 0.5))

@app.route('/')
def index():
    return send_from_directory('../frontend', 'index.html')

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    name = data.get('name')
    image_b64 = data.get('image')
    if not name or not image_b64:
        return jsonify({'ok':False, 'error':'name and image required'}), 400
    img = b64_to_rgb(image_b64)
    enc = get_face_encoding_from_bgr(img)
    if enc is None:
        return jsonify({'ok':False, 'error':'no face detected'}), 400
    conn = get_connection()
    cursor = conn.cursor()
    try:
        blob = pickle.dumps(enc, protocol=pickle.HIGHEST_PROTOCOL)
        cursor.execute('INSERT INTO users (name, encoding) VALUES (%s, %s)', (name, blob))
        conn.commit()
    except Exception as e:
        conn.rollback()
        cursor.close()
        conn.close()
        return jsonify({'ok':False, 'error':str(e)}), 500
    cursor.close()
    conn.close()
    return jsonify({'ok':True, 'name':name})

@app.route('/authenticate', methods=['POST'])
def authenticate():
    data = request.json
    image_b64 = data.get('image')
    if not image_b64:
        return jsonify({'ok':False, 'error':'image required'}), 400
    img = b64_to_rgb(image_b64)
    enc = get_face_encoding_from_bgr(img)
    if enc is None:
        return jsonify({'ok':False, 'error':'no face detected'}), 400
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, name, encoding FROM users')
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    if not rows:
        return jsonify({'ok':False, 'error':'no registered users'}), 404
    names = []
    known_encs = []
    for r in rows:
        names.append(r[1])
        known_encs.append(pickle.loads(r[2]))
    dists = np.linalg.norm(np.stack(known_encs) - enc, axis=1)
    best_idx = int(np.argmin(dists))
    best_dist = float(dists[best_idx])
    if best_dist <= THRESHOLD:
        return jsonify({'ok':True, 'name':names[best_idx], 'distance':best_dist})
    else:
        return jsonify({'ok':False, 'error':'no match', 'closest':names[best_idx], 'distance':best_dist}), 401

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
