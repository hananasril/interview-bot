# Simulasi Wawancara Kerja (CLI)

Chatbot terminal yang berperan sebagai pewawancara HRD untuk fresh graduate di Indonesia. Setiap jawaban kandidat mendapat umpan balik singkat, lalu pertanyaan berikutnya.

## Teknologi

- Python 3.9 atau lebih baru
- Claude API (Anthropic Python SDK), dengan respons yang ditampilkan bertahap (streaming)
- Model bisa diganti lewat variabel `ANTHROPIC_MODEL` (bawaan: `claude-sonnet-5-5`). Cek nama model terbaru di https://docs.claude.com

## Cara menjalankan

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="isi-api-key-kamu"   # Windows PowerShell: $env:ANTHROPIC_API_KEY="..."
python interview_bot.py
```

Ketik jawabanmu lalu tekan Enter. Ketik `keluar` untuk berhenti.

## Cara kerja

1. `SYSTEM_PROMPT` mengatur peran pewawancara dan format umpan balik.
2. Seluruh riwayat percakapan dikirim ke API di setiap giliran, karena model tidak menyimpan ingatan antarpanggilan.
3. Jika panggilan API gagal, pesan terakhir dibuang supaya kandidat bisa mengirim ulang.

## Catatan keamanan

Jangan menaruh API key di kode atau mengunggahnya ke GitHub. File `.env` sudah ada di `.gitignore`.

## Ide pengembangan

- Pilihan posisi (misalnya Production, Data, Supply Chain) agar pertanyaan lebih spesifik
- Menyimpan transkrip latihan ke file
- Skor akhir dan ringkasan area yang perlu diperbaiki
