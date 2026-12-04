# Reel Motion + Voiceover (VC 101)

![cover](assets/cover.png)

<img src="assets/preview.gif" width="270" align="right" alt="preview">

Template reel vertikal 9:16 berbasis HTML ([HyperFrames](https://www.npmjs.com/package/hyperframes) + GSAP) dengan voiceover AI bahasa Indonesia dari **edge-tts**, dipotong **per frasa** supaya animasi pas dengan suara.

Contoh hasil: reel **"VC 101 part 1: kenapa setengah investasi VC rugi tapi mereka tetap kaya"** untuk IG [@capt.ads](https://instagram.com/capt.ads). Video lengkap: [`assets/demo.mp4`](assets/demo.mp4).

**Masalah yang diselesaikan:** voiceover TTS biasanya dibuat satu file panjang, jadi animasi susah disinkronkan dan intonasinya datar. Di sini tiap frasa punya kecepatan (`rate`), nada (`pitch`), dan jeda sendiri. Hasilnya lebih hidup, dan timing tiap frasa tercatat otomatis untuk animasi.

## Isi repo

| File | Fungsi |
|---|---|
| `index.html` | Komposisi video (scene, teks, animasi) |
| `vo/phr.json` | Naskah per scene → per frasa: `[teks, rate, pitch, jeda_detik]` |
| `vo/gen_vo.py` | Bikin MP3 tiap frasa pakai edge-tts (suara `id-ID-ArdiNeural`) |
| `vo/build.py` | Potong hening, gabung per scene, tulis `timing.json` + `voiceover.mp3` |
| `fonts/` | Archivo + JetBrains Mono (lisensi OFL) |

## Cara pakai

Butuh: [Node.js](https://nodejs.org), [Python](https://python.org), dan [ffmpeg](https://ffmpeg.org/download.html).

```bash
pip install edge-tts

# 1. Edit naskah di vo/phr.json, lalu bikin suara
python vo/gen_vo.py vo

# 2. Gabung + hitung timing
python vo/build.py          # hasil: vo/voiceover.mp3 + vo/timing.json

# 3. Sesuaikan durasi scene di index.html pakai angka dari timing.json, lalu render
npx hyperframes preview     # lihat di browser
npx hyperframes render -o reel.mp4
```

Tips naskah: frasa pendek (3 sampai 6 kata), naikkan `pitch` di kata yang mau ditekankan, dan beri jeda 0.3 sampai 0.45 detik sebelum angka penting.

## Sumber data di video
- a16z, "Performance Data and the 'Babe Ruth' Effect in Venture Capital"
- Investopedia, "What Is Venture Capital?" dan "Two and Twenty"

---
Dibuat oleh [captFarhan](https://github.com/captfarhan) · konten di IG [@capt.ads](https://instagram.com/capt.ads)
