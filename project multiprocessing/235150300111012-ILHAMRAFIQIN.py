import re
import time
from collections import Counter
from multiprocessing import Pool, cpu_count

# Fungsi utilitas: ekstrak kata dari teks (mengabaikan kapitalisasi)
def words_from_text(text):
    """
    Mengembalikan list kata dari teks.
    Menggunakan regex \w+ untuk menangkap huruf/angka/underscore.
    Semua kata diubah ke huruf kecil agar perhitungan case-insensitive.
    """
    return re.findall(r"\w+", text.lower())

# Versi serial: baca seluruh file, hitung frekuensi kata, kembalikan top_n dan waktu eksekusi
def serial_count(filepath, top_n=20):
    t0 = time.perf_counter()  # waktu mulai pengukuran
    # Baca seluruh isi file sekaligus
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()
    # Hitung frekuensi kata menggunakan Counter
    counts = Counter(words_from_text(text))
    elapsed = time.perf_counter() - t0  # selisih waktu
    return counts.most_common(top_n), elapsed

# Fungsi untuk dipanggil di proses worker: hitung kata pada chunk (list baris)
def count_chunk(lines):
    """
    Menerima daftar baris, menggabungkannya jadi satu string,
    lalu menghitung frekuensi kata pada chunk tersebut.
    """
    text = " ".join(lines)
    return Counter(words_from_text(text))

# Versi parallel: bagi file menjadi beberapa chunk dan hitung di proses terpisah
def parallel_count(filepath, processes=None, top_n=20):
    # Jika processes None, gunakan jumlah CPU yang tersedia
    if processes is None:
        processes = max(1, cpu_count() - 0)

    # Baca file per-baris agar mudah dibagi menjadi chunk
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()

    # Tentukan ukuran chunk berdasarkan jumlah proses
    n = processes
    chunk_size = (len(lines) + n - 1) // n  # pembulatan ke atas
    # Buat list chunk; skip chunk kosong
    chunks = [lines[i:i+chunk_size] for i in range(0, len(lines), chunk_size) if lines[i:i+chunk_size]]

    t0 = time.perf_counter()  # mulai waktu parallel
    # Jalankan Pool dengan jumlah proses = jumlah chunk yang dibuat
    with Pool(processes=len(chunks)) as p:
        counters = p.map(count_chunk, chunks)

    # Gabungkan semua Counter dari worker menjadi satu Counter total
    total = Counter()
    for c in counters:
        total.update(c)

    elapsed = time.perf_counter() - t0
    return total.most_common(top_n), elapsed

# Fungsi bantu untuk mencetak hasil dengan format rapi
def print_top(label, items, elapsed):
    print(f"\n{label} (waktu: {elapsed:.3f} s)")
    for i, (w, c) in enumerate(items, 1):
        print(f"{i:2d}. {w} -> {c}")

# Entrypoint: jalankan serial lalu parallel, tampilkan perbandingan waktu
def main():
    filepath = "data.txt"  
    top_n = 20

    # Hitung secara serial
    serial_result, serial_time = serial_count(filepath, top_n=top_n)
    print_top("Serial - Top 20 kata", serial_result, serial_time)

    # Hitung secara parallel (gunakan cpu_count() secara default)
    processes = max(1, cpu_count() - 1)  # bisa diubah sesuai kebutuhan mis. 4
    parallel_result, parallel_time = parallel_count(filepath, processes=processes, top_n=top_n)
    print_top("Parallel - Top 20 kata", parallel_result, parallel_time)

    # Ringkasan perbandingan waktu
    print(f"\nPerbandingan waktu: serial {serial_time:.3f}s  |  parallel {parallel_time:.3f}s")

if __name__ == "__main__":
    main()
