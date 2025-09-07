import base64
import io
from PIL import Image
import numpy as np
import face_recognition

def b64_to_rgb(b64str):
    if b64str.startswith('data:'):
        b64str = b64str.split(',',1)[1]
    data = base64.b64decode(b64str)
    img = Image.open(io.BytesIO(data)).convert('RGB')
    arr = np.array(img)[:,:,::-1]  # RGB->BGR
    return arr

def get_face_encoding_from_bgr(bgr_image):
    rgb = bgr_image[:,:,::-1]
    boxes = face_recognition.face_locations(rgb, model='hog')
    if not boxes:
        return None
    encs = face_recognition.face_encodings(rgb, boxes)
    if not encs:
        return None
    return encs[0]
