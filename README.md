# REST API Sederhana Menggunakan Flask

## Deskripsi
Project ini merupakan aplikasi REST API sederhana menggunakan framework Flask. API digunakan untuk mengelola data kota dengan operasi dasar CRUD (Create, Read, Delete).

Data disimpan sementara menggunakan struktur list Python sehingga tidak memerlukan database.

## Fitur
- Menampilkan seluruh data kota
- Menampilkan data berdasarkan kode
- Menambahkan data baru
- Menghapus data berdasarkan kode

## Teknologi yang Digunakan
- Python
- Flask
- JSON

## Struktur Data

Contoh data:

```json
[
    {
        "kode": 1,
        "nama": "Jakarta"
    },
    {
        "kode": 2,
        "nama": "Bandung"
    }
]
```

## Instalasi

1. Clone repository

```bash
git clone https://github.com/username/nama-project.git
```

2. Masuk ke folder project

```bash
cd nama-project
```

3. Install Flask

```bash
pip install flask
```

4. Jalankan program

```bash
python app.py
```

Server akan berjalan pada:

```bash
http://127.0.0.1:5000
```

## Endpoint API

### 1. Menampilkan seluruh data

Method:

```http
GET /data
```

Contoh:

```http
http://127.0.0.1:5000/data
```

Response:

```json
[
    {
        "kode": 1,
        "nama": "Jakarta"
    },
    {
        "kode": 2,
        "nama": "Bandung"
    }
]
```

---

### 2. Menampilkan data berdasarkan kode

Method:

```http
GET /data/<kode>
```

Contoh:

```http
http://127.0.0.1:5000/data/1
```

Response:

```json
{
    "kode": 1,
    "nama": "Jakarta"
}
```

---

### 3. Menambahkan data

Method:

```http
POST /data
```

Body JSON:

```json
{
    "kode": 3,
    "nama": "Surabaya"
}
```

Response:

```text
OK
```

---

### 4. Menghapus data

Method:

```http
DELETE /data/<kode>
```

Contoh:

```http
http://127.0.0.1:5000/data/2
```

Response:

```text
OK
```

## Catatan
- Data belum menggunakan database.
- Data akan kembali ke nilai awal ketika server dihentikan.
- Project ini dibuat untuk pembelajaran dasar Flask REST API.
