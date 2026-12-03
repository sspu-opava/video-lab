# VIDEO-LAB 05 – OBS Studio: Screencasting

Samostatná výuková aplikace ve stylu předchozích lekcí. Rozbal celý adresář, otevři `index.html`. Doporučené spuštění: ve složce spusť `python -m http.server 8000`, otevři `http://localhost:8000`. Funguje bez externích knihoven a internetu. OBS, VLC a Kdenlive jsou potřeba jen pro skutečné praktikum; aplikace je nenahrazuje.

## Obsah
- 8 interaktivních nástrojů: zachycení zdroje, vrstvy a PIP, studio režim, zvukový mix, matice stop, záznamový rozpočet, diagnostika a kontrolní seznam.
- 15 testových otázek s vysvětlením.
- Cvičná stránka `cvicna-stranka.html` pro natáčení bezpečného screencastu.
- Čtyři syntetické zvukové zdroje z LAB 04, jeden animovaný klip z LAB 10, MKV se třemi skutečnými AAC stopami vytvořený FFmpeg.
- Průběžné ukládání nastavení, poznámek a výsledků do localStorage; záloha JSON a protokol Markdown. Záloha neobsahuje skutečný záznam, ani jednotlivé odpovědi testu, pouze poslední skóre.
- 12 symbolických bloků: 2 videa, 3 infografiky, 7 autentických snímků rozhraní. Přesné názvy a prompty jsou v `docs/MEDIA-PROMPTS.md`. Po uložení média na předepsanou cestu se zobrazí po načtení lekce.

## Limity
Interaktivní modely nic nesnímají, nenahrávají ani nestreamují; skutečné natáčení probíhá v OBS. Rozhraní modelu není screenshot OBS. Mixážní model používá statickou amplitudovou kompresi a tvrdé omezení špiček, nikoli skutečné algoritmy OBS. Soubory využívají syntetický hlas a hudbu. Návod je zaměřen na Windows; názvy položek a podporované enkodéry se liší podle verze, jazyka a zařízení. Pro testy použij neosobní data. Veřejná publikace není povinná.

`docs/METODIKA.md` obsahuje harmonogram, řešení, rubriku. `docs/OVERENI.md` dokumentuje skutečné provedené kontroly. `docs/ZDROJE.md` uvádí oficiální dokumentaci.
