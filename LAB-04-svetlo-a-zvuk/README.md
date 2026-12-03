# VIDEO-LAB 04 — Světlo a zvuk

Samostatná výuková lekce (verze 1.0), navazující na LAB 01–03. Otevři `index.html` po rozbalení ZIP. Není zapotřebí instalovat knihovny ani mít přístup k internetu. Pokud prohlížeč omezuje místní soubory, ve složce lekce spusť `python -m http.server 8000` a otevři `http://localhost:8000`.

## Obsah

- 7 laboratoří: tříbodové světlo, geometrie polostínu, WB, směrovost mikrofonu, zisk a clipping, poslech a akustika, synchronizace zvuku a mix.
- 7 samostatných syntetických WAV souborů (hlas s českou syntézou eSpeak, zvukové efekty a vlastní hudební plocha); 48 kHz, mono, PCM 16 bitů. Přesná metadata v `docs/audio-metadata.json`.
- Interaktivní audio používá vložené PCM 24 kHz, aby fungovalo i bez fetch a serveru. Export Foley Lab je převzorkován lineární interpolací na PCM 48 kHz / 16 bitů; nepřidává tím nové zvukové detaily. Obsahuje případný ochranný útlum špiček. Poslech má samostatný pevný bezpečnostní útlum.
- 15 testových úloh, rychlé kontroly, pracovní poznámky a evidence zkoušek. Hranice splnění 12/15. Export .md a záloha .json. Poznámky a skóre se pokouší ukládat lokálně, podle nastavení prohlížeče.
- 10 symbolických mediálních bloků, prompty v `docs/MEDIA-PROMPTS.md`. SC-04 je požadavek na skutečný screenshot, ne generování. Po doplnění přesně pojmenovaného souboru se stránka pokusí načíst médium automaticky.

## Složky

`assets/` — styly, skripty, vestavěná data a úvodní SVG; `media/audio/` — hotové zvukové ukázky; `media/video/` — tři filmové ilustrace pro VL-12, VL-13 a VL-21; `media/images/` — místo pro další obrazová média; `docs/` — prompty, metodika, metadata a ověření.

Zvukové ukázky nejsou skutečné nahrávky mikrofonů. Světelné modely jsou zjednodušené výpočetní demonstrace. Pro skutečné měření použij dostupnou kameru, světla a mikrofon. Nepřekrývej horké lampy ani větrání, před poslechem nastav nízkou hlasitost.
