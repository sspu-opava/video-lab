# VIDEO-LAB 08 – Kdenlive: Pokročilá postprodukce

**Za hranicí záběru.** Samostatná webová lekce, 4–5 vyučovacích hodin. Navazuje na LAB 07 a připravuje film pro LAB 09. Vizuální identita převzata z předchozích částí VIDEO-LAB.

## Spuštění

1. Rozbal celý ZIP, zachovej složky a otevři `index.html` v moderním Chrome/Edge/Firefox.
2. Doporučený postup při blokování lokálních souborů: ve složce lekce spusť `python -m http.server 8000`, otevři `http://localhost:8000`.
3. K praktické práci nainstaluj Kdenlive z https://kdenlive.org/ a VLC. Webové modely nevyžadují externí knihovny, přístup ke kameře ani internet. Přístup k dokumentaci je dobrovolný a vyžaduje internet.

## Obsah

- 8 laboratoří: pořadí efektů; klíčové snímky; barvy a scopes; lokální masky; chroma key; tracking; rychlost; zvuk.
- 15 testových úloh s vysvětlením a procenty. Kontrolní seznam, pracovní protokol, přenositelná záloha JSON, světlý a tmavý režim.
- 9 MP4 (6 chroma záběrů, tracking, 50fps zdroj, referenční film), 3 WAV a 1 testovací obrazec PNG. Další statické náhledy a dekódované snímky jsou v `assets/`.
- Export PNG, klíčových snímků TSV, souřadnic trackeru TSV, 8s WAV (24 kHz, mono, 16 bitů), protokolu MD a zálohy JSON. TSV nejsou formáty projektů Kdenlive; hodnoty se zadávají ručně.

## Doplňování médií

Soubor `docs/MEDIA-PROMPTS.md` obsahuje 27 položek, z toho 10 videopromptů, 8 infografik a 9 instrukcí k autentickým screenshotům. Ulož video jako `media/video/ID.mp4`, obrázek jako `media/images/ID.png` (přesný název v bloku). Po obnově stránky se místo symbolického bloku zobrazí médium, pokud ho prohlížeč umí načíst. Neměň cvičné soubory v `media/test`, pokud chceš zachovat shodu s dekódovanými snímky a metodikou.

## Omezení

Jde o didaktické webové modely, nikoli náhradu Kdenlive. Náhledy videa pracují s dekódovanými snímky 320 × 180 v JPEG kontaktních listech; samostatná MP4 mají původní parametry. Simulace neprovádí skutečný render filmu ani export projektu `.kdenlive`. Barevný model, maskování, chroma key, tracking a audio algoritmy jsou zjednodušené. Fotografické filmové ukázky HP a skutečné screenshoty zatím nejsou přiloženy. Podrobnosti viz `docs/OVERENI.md` a `docs/ZDROJE.md`.
