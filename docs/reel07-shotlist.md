# Reel 07 — Bambella · مشاية أطفال متعددة الوظائف
15.5s · 1080x1920 · 30fps · 120 BPM · Arabic RTL · no voice (music + SFX). Built from the poster image only (assets/source.png → cut.py cutouts).
Look: the poster's cream ground (#FEF5EC), orange blob top-right, teal blob bottom-left, navy text, yellow / pink / teal / orange accents. Fonts: Baloo Bhaijaan 2 (Arabic), Nunito (URL).

| # | Time | Visual | Text |
|---|---|---|---|
| 1 | 0–2.4 | Blobs grow in, logo pops with sparkles, yellow pill pops with dash bursts | من المنتجات المميزة |
| 2 | 2.4–6.0 | Walker rolls in from the right (tilt, speed lines, land), headline rises, pink pill grows, words pop one by one | مشاية أطفال متعددة الوظائف · عملية • آمنة • قابلة للطي |
| 3 | 6.2–8.5 | Feature card 1; walker goes up/down twice with a height guide | ارتفاع قابل للتعديل |
| 4 | 8.5–10.8 | Feature card 2; six teal rings numbered 1–6 pop on the wheels, walker rolls back and forth | 6 عجلات لثبات أفضل |
| 5 | 10.8–12.8 | Feature card 3; zoom into the toy panel with sparkles | لوحة ألعاب أمامية |
| 6 | 12.8–15.5 | End card: logo, walker, CTA, orange URL button with shine + press | اطلبها الآن من · bambellastore.com |

Rebuild: `python3 -I cut.py` · `node audio/build.mjs` · `node render.mjs --fps 30` · mux out/silent.mp4 + out/mix.wav → out/final.mp4
