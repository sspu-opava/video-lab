# Ověření LAB 04

- Node.js: syntaktická kontrola JavaScriptu.
- Chromium 144 / Playwright: vložená kopie stránky s totožnými skripty, CSS a médii převedenými na data URL. Bez výjimek JavaScriptu. Přepnutí předvolby světel, výpočet 25 % osvětlenosti pro d = 200 cm, WB neutrální při shodě, nulová citlivost kardioidy vzadu, clipping při zvýšení zisku, změna času ruchu. Všechny 7 experimentů mají inicializovaný výstup. Spuštění a zastavení Web Audio modelů bez zaznamenané výjimky; fyzický poslech na reproduktoru nebyl v prostředí možný.
- Načtení metadat jednoho WAV vloženého jako data URL (8 s). Metadata všech WAV kontrolována scipy.io.wavfile; export mixu skutečně vytvořil WAV 48 kHz, 384 000 vzorků, 8 s.
- Test: 0 % při prázdných odpovědích a 100 % při všech správných odpovědích. Přepínač dokončení, export Markdown, export a import JSON, motiv a mobilní navigace při šířce 390 px bez horizontálního přetečení.
- Omezení: politika prohlížeče zablokovala navigaci na file:// i testovací doménu. Přímé načtení relativních cest na počítači a trvalé localStorage po restartu nebylo ověřeno; vložená kopie neumožňuje plně ověřit tyto vlastnosti. Generované filmové klipy a finální infografiky nejsou v balíku. V běžném prohlížeči lze použít lokální server podle README.
