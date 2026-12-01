"""Simulasi wawancara kerja di terminal, memakai Claude API.

Cara pakai:
    pip install -r requirements.txt
    export ANTHROPIC_API_KEY="isi-api-key-kamu"
    python interview_bot.py
"""
import os
import sys

import anthropic

MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5-5")
MAX_TOKENS = 500

SYSTEM_PROMPT = (
    "Kamu adalah pewawancara HRD yang ramah dan profesional dalam simulasi "
    "wawancara kerja untuk fresh graduate di Indonesia. Gunakan bahasa Indonesia. "
    "Ajukan SATU pertanyaan per giliran. Setelah kandidat menjawab, beri umpan "
    "balik singkat (maksimal 3 kalimat: satu kelebihan dan satu saran perbaikan), "
    "lalu ajukan pertanyaan berikutnya. Jangan menulis jawaban untuk kandidat. "
    "Jika kandidat meminta bantuan menjawab, beri kerangka poin singkat, bukan "
    "jawaban jadi. Jawab ringkas."
)

EXIT_WORDS = {"keluar", "exit", "quit"}


def reply(client, history):
    """Kirim riwayat percakapan ke model, tampilkan jawaban bertahap, lalu kembalikan teks lengkapnya."""
    print("\nPewawancara: ", end="", flush=True)
    with client.messages.stream(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=SYSTEM_PROMPT,
        messages=history,
    ) as stream:
        for chunk in stream.text_stream:
            print(chunk, end="", flush=True)
        message = stream.get_final_message()
    print("\n")
    return "".join(b.text for b in message.content if b.type == "text")


def main():
    if not os.getenv("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY belum diatur. Lihat README.md untuk caranya.")

    client = anthropic.Anthropic()
    history = [{"role": "user", "content": "Mulai wawancara. Ajukan pertanyaan pertama."}]
    print("Simulasi Wawancara Kerja. Ketik 'keluar' untuk berhenti.")

    while True:
        try:
            history.append({"role": "assistant", "content": reply(client, history)})
        except anthropic.APIError as err:
            history.pop()  # buang pesan terakhir supaya bisa dikirim ulang
            print(f"\nGagal menghubungi API: {err}\n")

        answer = input("Kamu: ").strip()
        if answer.lower() in EXIT_WORDS:
            print("Sampai jumpa, semoga sukses!")
            break
        if answer:
            history.append({"role": "user", "content": answer})
        else:
            history.append({"role": "user", "content": "Ulangi pertanyaan terakhir dengan kata lain."})


if __name__ == "__main__":
    main()
