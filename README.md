# character-face-lock

Skill agent untuk menjaga **satu karakter tetap satu wajah** di banyak ekspresi,
pose, dan aset bermerek. Wajah dikunci ke satu potret netral (face-lock), lalu
setiap ekspresi baru selalu digenerate dari potret itu dengan input fidelity
tinggi. Hasilnya: orangnya tidak berubah-ubah, ekspresinya bebas berganti.

Repo ini sudah siap pakai untuk duo maskot SNISHOP: **Nish** dan **Naya**.

## Isi repo

| Path | Keterangan |
| --- | --- |
| `SKILL.md` | Instruksi utama untuk agent (frontmatter skill) |
| `assets/snishop/nish/nish-face-lock.png` | Potret netral Nish, wajah yang dikunci |
| `assets/snishop/naya/naya-face-lock.png` | Potret netral Naya, wajah yang dikunci |
| `assets/snishop/nish/nish-01..08-*.png` | 8 pose final Nish, PNG lossless 1024×1536, badge sudah berlogo SN |
| `assets/snishop/naya/naya-01..08-*.png` | 8 pose final Naya, PNG lossless 1024×1536, badge sudah berlogo SN |
| `assets/snishop/nish-all-poses.png` | Contact sheet 8 pose Nish |
| `assets/snishop/naya-all-poses.png` | Contact sheet 8 pose Naya |
| `assets/snishop/characters.json` | Profil karakter dan teks pose bawaan |
| `assets/snishop/badge-boxes.json` | Koordinat badge terverifikasi untuk 16 pose |
| `assets/snishop/logo-snishop-mark.png` | Monogram SN untuk kartu nama |
| `scripts/make_prompt.py` | Menyusun prompt ekspresi dari profil karakter |
| `scripts/add_logo_to_badge.py` | Menempelkan logo ke kartu badge |
| `scripts/contact_sheet.py` | Membuat contact sheet berlabel untuk QA |
| `references/face-lock-workflow.md` | Alur lengkap, QA gate, troubleshooting |
| `references/expression-library.md` | Rumus pose, 16 pose, ide pose tambahan |
| `references/snishop-brand.md` | Brand, aturan karakter, spesifikasi badge dan logo |

## 16 pose yang sudah jadi

**Nish**: thinking, explaining, thumbsup, surprised, presenting, celebrating,
skeptical, confused.

**Naya**: thinking, explaining, surprised, presenting, celebrating, skeptical,
excited, clipboard.

Setiap pose sudah memakai lanyard biru dan badge putih dengan monogram SN.

## Cara pakai cepat

```bash
# 1. lihat karakter dan nama pose
python scripts/make_prompt.py --list

# 2. susun prompt ekspresi (kirim bersama face-lock sebagai gambar referensi)
python scripts/make_prompt.py --character nish --pose-name thinking
python scripts/make_prompt.py --character naya --pose "She waves hello with her right hand..."

# 3. tempel logo SN ke badge (tanpa box = deteksi otomatis)
python scripts/add_logo_to_badge.py --image raw.png \
  --logo assets/snishop/logo-snishop-mark.png --out final.png \
  --box 493,801,555,872 --frame blue

# 4. batch dari manifest
python scripts/add_logo_to_badge.py --manifest assets/snishop/badge-boxes.json \
  --logo assets/snishop/logo-snishop-mark.png --out-dir out/

# 5. contact sheet berlabel
python scripts/contact_sheet.py --out sheet.png --labels --dir out/
```

Kebutuhan: Python 3.9+, Pillow, numpy. Penempelan logo berjalan lokal, tanpa
kredit image generation.

## Aturan yang menjaga wajah tetap sama

- Selalu generate dari file face-lock, bukan dari ekspresi yang sudah jadi.
- Satu gambar satu karakter satu ekspresi, full body, kedua sepatu kelihatan.
- Sebut warna baju di setiap prompt: `navy blue chinos`, `straight navy
  knee-length skirt`, `plain white sneakers without any letters`.
- Akhiri prompt dengan `no text, no letters, no watermark, no other people,
  no extra logos`. Logo badge ditempel belakangan, bukan digenerate.
- Generate ulang kalau gagal QA, jangan diedit wajahnya.

## Lisensi dan kepemilikan

Kode dan skrip: MIT. Karakter Nish, Naya, dan logo SNISHOP adalah milik
PT SNISHOP NETWORK INDONESIA. Jangan dipakai sebagai maskot merek lain.
