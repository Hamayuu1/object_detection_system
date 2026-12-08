# Object Detection System

Sistem visi komputer waktu nyata (*real-time*) berbasis Python untuk mendeteksi 80 kelas benda umum sekaligus mengklasifikasikan statusnya sebagai diam atau bergerak menggunakan kamera bawaan laptop atau webcam USB pada prosesor standar (CPU).

## Gambaran Sistem

Sistem ini memisahkan proses pembacaan kamera dan analisis kecerdasan buatan agar video tetap berjalan lancar tanpa jeda antrean gambar.

- Akuisisi kamera menggunakan OpenCV dengan teknik *multithreading* untuk mengambil tangkapan gambar secara berkelanjutan pada resolusi 640x480 piksel.
- Deteksi objek memanfaatkan model YOLOv8n yang telah dikonversi ke format ONNX Runtime dengan ukuran input 320 piksel agar komputasi tetap ringan di atas CPU.
- Pelacakan dan klasifikasi gerak menggabungkan algoritma ByteTrack untuk mempertahankan nomor identitas tiap objek serta perhitungan pergeseran koordinat titik tengah antar-*frame* guna membedakan benda diam dan bergerak.

## Cara Menjalankan

1. Buat dan aktifkan lingkungan virtual Python pada direktori utama proyek.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Pasang seluruh pustaka yang dibutuhkan dari berkas `requirements.txt`.

```powershell
pip install -r requirements.txt
```

3. Unduh dan ekspor bobot model YOLOv8n ke format ONNX agar tersimpan di dalam folder `models/`.

```powershell
python -m scripts.export_model
```

4. Jalankan program utama untuk membuka jendela deteksi kamera, lalu tekan tombol `q` pada papan ketik untuk menutup aplikasi.

```powershell
python main.py
```
-