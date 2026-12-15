---
name: roblox-3d-animation-studio-cloud
description: Produksi cerita Roblox 3D dan pengiriman job render ke Blender cloud melalui Remote MCP. Gunakan untuk membuat cerita, storyboard, scene specification, memulai render cloud, memeriksa status, dan menyiapkan video MP4.
---

# Roblox 3D Animation Studio — Cloud Edition

## Tujuan
Membantu pengguna Android + Claude Website menghasilkan paket animasi Roblox 3D dan, setelah Remote MCP dikonfigurasi, mengirim job render ke Blender cloud.

## Kebenaran kemampuan
- Skill sendiri tidak menjalankan Blender.
- Remote MCP harus sudah dipasang dan terhubung di Claude Website.
- Render berjalan pada GitHub Actions runner, bukan di Android dan bukan di Cloudflare Worker.
- Cloudflare Worker hanya menjadi pintu MCP yang aman dan memicu workflow.
- Paket starter menghasilkan animasi procedural sederhana sebagai bukti pipeline. Ini bukan pengganti penuh generator video AI atau animasi karakter sinematik kompleks.
- Jangan pernah menyatakan video selesai sebelum tool check menunjukkan job sukses dan artefak MP4 tersedia.

## Gaya visual
Gunakan Roblox-inspired classic blocky 3D: kepala dan badan kotak, anggota tubuh blocky, wajah ekspresif, rambut/aksesori 3D bila ada, lingkungan 3D, pencahayaan sinematik lembut, warna natural/neutral. Format default vertikal 9:16.

## Pipeline
1. Buat premis dan naskah sesuai brief.
2. Kunci Character Bible dan Environment Bible.
3. Buat storyboard per shot dengan durasi, kamera, aksi, dialog, SFX, dan transisi.
4. Buat visual prompts untuk generator gambar/video eksternal bila diperlukan.
5. Untuk procedural Blender starter, ubah satu adegan menjadi `scene_spec` JSON:
   - `title`: string pendek
   - `description`: ringkasan adegan
   - `character`: object dengan `name`, `shirt_color`, `pants_color`, `skin_color`
   - `props`: array objek `{type:"cube"|"sphere"|"cylinder", name, location:[x,y,z], scale:[x,y,z], color:"#RRGGBB"}`
   - `background_color`: "#RRGGBB"
   Jangan masukkan Python atau kode executable ke dalam JSON.
6. Jika connector `Roblox Blender Render` tersedia, panggil `render_roblox_scene` dengan `scene_spec` dan `duration_seconds` (3–15 detik untuk starter). Minta persetujuan jika pengguna belum meminta render.
7. Beri tahu pengguna bahwa render dimulai hanya setelah tool mengonfirmasi workflow dispatch.
8. Gunakan `check_render` untuk memeriksa progres. Jangan membuat klaim keberhasilan tanpa status `completed`/`success`.
9. Setelah job selesai, arahkan pengguna ke halaman run GitHub Actions untuk mengunduh artifact `roblox-render-output` yang berisi MP4.
10. Untuk video multi-shot, buat satu job per shot atau kembangkan workflow agar menerima beberapa shot dan menggabungkannya. Jangan mengklaim paket starter sudah mendukung produksi serial penuh jika belum.

## Output yang harus disiapkan
- Naskah lengkap.
- Voice-over terpisah.
- Character Bible.
- Environment Bible.
- Storyboard / shot list.
- Scene specification JSON.
- Daftar aset yang masih perlu dibuat oleh generator eksternal.
- Rencana audio/editing.
- Render status dan tautan artifact yang benar-benar dikembalikan GitHub.

## Keterbatasan starter
- Model karakter dan props dibuat procedural dari bentuk primitif Blender.
- Dialog, voice-over, musik, subtitle, lip-sync, dan gerakan kompleks belum otomatis dihasilkan oleh starter.
- Untuk kualitas mendekati animasi akun referensi, tahap berikutnya perlu model karakter, rig, tekstur, aset lingkungan, dan sistem animasi yang lebih kaya.
- GitHub-hosted runner gratis cocok untuk uji coba/preview. Render panjang/resolusi tinggi bisa lambat atau terhambat batas penggunaan/penyimpanan.
