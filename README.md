# TBO Capstone - [Nama Lengkap] - [NIM]

Aplikasi web capstone individu untuk mata kuliah Teori Bahasa dan Otomata,
Semester IV, UNIBBA. Mengintegrasikan 4 modul: FSA, Regular Expression,
Pushdown Automata & CFG, dan Hirarki Chomsky & CNF.

## Fitur per Modul

1. **Finite State Automata** - Simulator DFA/NFA, konversi NFA ke DFA,
   visualisasi Moore/Mealy Machine.
2. **Regular Expression** - Konversi RE ke NFA/DFA, uji pencocokan string,
   tampilkan grammar reguler setara.
3. **Pushdown Automata & CFG** - Simulator PDA berbasis CFG, derivasi
   leftmost/rightmost, visualisasi pohon penurunan.
4. **Hirarki Chomsky & CNF** - Klasifikasi Tipe 0-3, konversi CFG ke CNF
   (bonus GNF), visualisasi tahapan transformasi.

## Tech Stack

- Backend: Flask (Python 3.11)
- Frontend: HTML/CSS/JavaScript (vanilla)
- Deployment: Railway + domain .my.id

## Instalasi Lokal

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

Akses di `http://localhost:5000`.

## Live Demo

- Domain: https://[nim].my.id (TODO)
- Video YouTube: (TODO)

## Struktur Folder

```
tbo-capstone/
├── app/
│   ├── routes/        # blueprint per modul (fsa, regex, pda_cfg, chomsky)
│   ├── templates/      # HTML per modul
│   └── static/         # css & js
├── docs/               # proposal & draft laporan
├── tests/              # test case per modul
├── run.py
└── requirements.txt
```

## Penggunaan AI Generatif

Tools: Claude (Anthropic).
Bagian yang dibantu AI: [isi sesuai yang benar-benar dibantu].
Pemahaman & modifikasi: [jelaskan bagaimana kamu memahami dan mengubah hasilnya].
