# Ověření LAB 05

## Funkční kontrola
Chromium (Playwright), vložená kopie HTML se stejnými skripty a CSS a vloženou úvodní grafikou. Lokální HTTP adresa byla bezpečnostní politikou testovacího prostředí zablokována (`ERR_BLOCKED_BY_ADMINISTRATOR`).

- Capture: záznam okna/obrazovky, citlivý údaj a výstupní upozornění.
- Composition: přesun kamery pod obrazovku a obnovení předvolby PIP.
- Studio: změna náhledu bez změny programu a dokončení prolnutí.
- Mixer: inicializace AudioContext, zahájení a zastavení přehrávání, stažení WAV. FFprobe potvrzuje PCM s16le, mono, 48 kHz, přesně 8 sekund. Fyzický poslech na reproduktoru nebyl testován.
- Tracks: vypnutí stopy, přepočet velikosti z 318 na 312 MB, obnovení matice.
- Diagnostika: 5/5; test: 0/15 a 15/15.
- Přepnutí motivu, dokončení kapitoly, export Markdown, export a import JSON a obnova poznámek.
- Mobilní navigace při šířce 390 px bez vodorovného přetečení stránky.
- Cvičná stránka: změna intenzity na 25 % a odpovídající zobrazení hodnoty.
- Bez neošetřených výjimek v provedeném testu.

## Média
FFprobe: tri-stopy.mkv obsahuje H.264 a 3 AAC stopy s názvy Mix, Komentar, Hudba. Viz tri-stopy-metadata.json. Modelová média jsou syntetická nebo animovaná a nebyla zaznamenána v OBS.

## Neověřené
Trvalé localStorage po opětovném otevření na skutečné adrese, automatické načítání doplněných médií z relativních cest, reálné zachycení ve skutečném OBS a přehrávání/export přes VLC či Kdenlive nebyly v tomto prostředí plně prověřeny. Simulace neprovádí skutečný záznam obrazovky. Návod vychází z oficiální dokumentace, nikoli z testu konkrétní nainstalované verze OBS.
