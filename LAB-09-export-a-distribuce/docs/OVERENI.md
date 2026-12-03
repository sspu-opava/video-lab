# Ověření LAB 09

## Funkční kontrola
- JavaScript prošel `node --check`.
- Playwright/Chromium: vložená kopie skutečného HTML, CSS a JavaScriptu bez chyb `pageerror`. Ověřen render celého projektu a zóny (25/50 fps, neplatný interval), exportní profil, výběr kompresní varianty a lupa, přepnutí remux/transkódování, kalkulátor velikosti (307,2 MB), viditelnost a živý náhled textu, kontrola titulkových intervalů včetně překryvu, přidání titulku, checklist, test 0/15 a 15/15, export publikační karty, SRT, Markdown a JSON, import zálohy, světlý motiv a mobilní navigace bez horizontálního přetečení stránky při šířce 390 px.
- Přímý přístup k lokálnímu serveru byl blokován politikou testovacího prohlížeče (ERR_BLOCKED_BY_ADMINISTRATOR). Proto nebylo plně ověřeno přehrávání z relativních cest, automatické načítání doplněných médií ani obnovení localStorage po novém otevření. Export/import souborů byl ověřen. Testované modely neprovádějí renderování ani transkódování skutečného videa v prohlížeči.

## Média
FFprobe ověřil všech 7 videí; skutečné údaje jsou v media-metadata.json. Kompresní klipy: 6 s, 1920 × 1080, 25 fps, H.264. PNG výřezy 640 × 360 byly dekódovány z klipů v čase 3 s. MP4 a MKV mají shodný SHA-256 dekódovaného obrazu: `6f2560c2646fa7a5eddbff9c20b5e242c26742fdcae9fa0057e9b95084a80c66`. Ověřeno příkazem `ffmpeg -v error -i SOUBOR -map 0:v:0 -f hash -hash sha256 -`. Časování a režie kontejneru se mírně liší; hash zvuku nebyl ověřován. WebM byl překódován na 1280 × 720, VP9 a Opus. Přiložený master vychází z již komprimovaného syntetického zdroje, nikoli nekomprimovaného originálu. Zdrojové klipy a jejich kompresní varianty byly převzaty z LAB 01; syntetický hlas z LAB 04. Žádné skutečné filmové klipy ani screenshoty aplikací nebyly generovány či pořízeny.

## Meze
Návody vycházejí z oficiální dokumentace; aplikace Kdenlive, HandBrake, VLC a YouTube Studio nebyly v testu ovládány. Publikační karta je lokální návrh, nic nenahrává. Náhled je kompoziční model, ne exportovaný PNG. Čas přenosu a velikost v kalkulátoru jsou teoretické odhady; kvalita komprese je subjektivní a závisí na zdroji. Dvě videa se spouštějí společně, nikoli se zaručenou snímkovou synchronizací.
