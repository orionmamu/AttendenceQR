from flask import Flask, render_template, request, send_from_directory
import qrcode
from PIL import Image
from resizeimage import resizeimage
import os
import cv2
import numpy as np
import pyzbar.pyzbar as pyzbar
from datetime import datetime

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'Student_QR'

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generator')
def generator():
    return render_template('generator.html')

@app.route('/generate_qr', methods=['POST'])
def generate_qr():
    data = request.form
    
    # Create QR data string
    qr_data = f"Student ID: {data['student_id']}\n"
    qr_data += f"Student Name: {data['student_name']}\n"
    qr_data += f"Department: {data['department']}\n"
    qr_data += f"Class: {data['class']}\n"
    qr_data += f"Phone: {data['phone']}\n"
    qr_data += f"Alternate Phone: {data['alt_phone']}"
    
    # Generate QR code
    filename = f"std_{data['student_id']}.png"
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    qr = qrcode.make(qr_data)
    qr = resizeimage.resize_cover(qr, [300, 300])
    qr.save(filepath)
    
    return {'status': 'success', 'qr_url': f'/qr_codes/{filename}'}

@app.route('/qr_codes/<filename>')
def get_qr(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/scanner')
def scanner():
    return render_template('scanner.html')

@app.route('/scan_qr', methods=['POST'])
def scan_qr():
    # This would be replaced with actual scanning logic
    # For now, we'll simulate it
    return {'status': 'success', 'data': 'Simulated QR data'}

@app.route('/saved_qr_codes')
def saved_qr_codes():
    # List all generated QR codes
    qr_files = []
    qr_dir = os.path.join(app.config['UPLOAD_FOLDER'])
    if os.path.exists(qr_dir):
        qr_files = [f for f in os.listdir(qr_dir) if f.endswith('.png')]
    return render_template('saved_qr_codes.html', qr_files=qr_files)
if __name__ == '__main__':
    app.run(debug=True)


    SCANNED_FILE = 'scanned_qr_codes.txt'

def log_scan(data):
    with open(SCANNED_FILE, 'a') as f:
        f.write(f"{datetime.now().isoformat()}|{data}\n")

@app.route('/scanned_qr_codes')
def scanned_qr_codes():
    scans = []
    if os.path.exists(SCANNED_FILE):
        with open(SCANNED_FILE, 'r') as f:
            scans = [line.strip().split('|', 1) for line in f.readlines()]
    return render_template('scanned_qr_codes.html', scans=scans)


@app.route('/scan_qr', methods=['POST'])
def scan_qr():
    # Get the scanned data from request
    scanned_data = request.json.get('data')
    
    # Log the scan
    log_scan(scanned_data)
    
    return {'status': 'success', 'data': scanned_data}

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/login')
def login():
    return render_template('login.html')