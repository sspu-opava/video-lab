# Ověření LAB 07

- JavaScript: `node --check assets/lesson.js`.
- Chromium/Playwright: přímá navigace na testovací adresu odmítnuta (`ERR_BLOCKED_BY_ADMINISTRATOR`). Funkční test proběhl na vložené kopii HTML, CSS a JavaScriptu se zabudovanými obrazovými náhledy a jedním MP4.
- Ověřeno: zóna 125 snímků / 5 s; split a undo; lift vnitřního klipu zachoval 21 s; extract 14 s; trim 0,8 s mezery; slip; ripple 20,2 s; append zóny 25,2 s; model Extract 10 s; viditelnost B-rollu; délka přechodu 1 s; zvukové výpočty včetně clippingu; kontrolní test 0 % a 100 %; změna pořadí klipů; motiv, pokrok a mobilní navigace; MD/TSV/JSON export a import zálohy. Mobilní viewport 390 px bez horizontálního přetečení stránky. Bez JavaScriptových výjimek.
- WAV export ověřen Python modulem wave: PCM, mono, 24 000 Hz, 168 000 vzorků, 7 s.
- Samostatný MP4 hook.mp4 byl v prohlížeči skutečně přehrán ze zabudované datové adresy, 1280 px šířka, čas přehrávání postoupil. Nebylo možné ověřit plynulé přehrávání celé sestavy ani relativní cesty, automatické načítání doplněných médií nebo localStorage po opětovném otevření stránky. Fyzický poslech nebyl ověřen.
- Kdenlive nebyl spuštěn; popisy vycházejí z oficiální příručky. Model časové osy je jednostopý, nepředstavuje plnou funkcionalitu Kdenlive a nevytváří render ani projekt .kdenlive. Přechody využívají statické snímky. Samotné modelové klipy jsou animace storyboardu. Budoucí filmové ukázky a screenshoty nejsou v balíku.
- Technické parametry médií: `media-metadata.json` (FFprobe).
