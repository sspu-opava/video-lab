# Ověření verze 1.0

- JavaScript: syntaktická kontrola Node.js.
- Chromium/Playwright: ověřena vložená kopie HTML, CSS a JavaScriptu s obrázky jako datovými URI. Otestovány všechny interaktivní modely, správná řešení testu (100 %), výpočet 61,44 MB, hranice vstupů, změna motivu, navigace, mobilní rozvržení, aktualizace postupu a export protokolu. Bez zachycených výjimek JavaScriptu.
- Přehrávání: FFprobe ověřil rozlišení, průměrnou snímkovou frekvenci, počet snímků, dobu trvání, kodek, velikost a datové toky všech devíti MP4. Z každého souboru byl dekódován náhledový snímek.
- Omezení testovacího prostředí: přímá navigace Chromium na file:// a localhost byla blokována správcovskou bezpečnostní politikou. Proto nebylo možné ověřit integrované přehrávání z relativních cest ani perzistenci localStorage po novém otevření v tomto prostředí. Při běžném otevření v lokálním prohlížeči použijte doporučení z README. Volitelná média nebyla vygenerována; jejich symbolické bloky jsou funkční.
