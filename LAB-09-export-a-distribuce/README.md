# VIDEO-LAB 09 – Export a distribuce

Verze 1.0 · samostatná offline výuková lekce (HTML, CSS, JS).

## Spuštění
Rozbal celý adresář a otevři `index.html` v moderním prohlížeči. Pro spolehlivější lokální ukládání a přehrávání lze ve složce lekce spustit `python -m http.server 8000` a otevřít `http://localhost:8000`. Výuka funguje offline, pouze odkazy na dokumentaci vedou na internet. Kdenlive, HandBrake, VLC a MediaInfo jsou samostatné volitelné aplikace potřebné pro praktické úlohy. FFmpeg je nepovinné rozšíření.

## Obsah
8 interaktivních laboratoří, 15 testových úloh, 7 skutečných videosouborů a 4 výřezy ze snímků. Poznámky a nastavení se ukládají do localStorage, pokud je povolené. Záloha JSON je přenositelná mezi instancemi LAB 09. Odpovědi testu nejsou uchovány, pouze poslední skóre. Export Markdown obsahuje protokol a publikační kartu. Editor SRT vytváří časované titulky bez nahrávání na internet.

## Média
`media/test/`: technické soubory. Čtyři varianty komprese jsou převzaté z LAB 01. `master.mp4` obsahuje stejný zdrojový obraz s přidanou českou syntetickou řečí z LAB 04 (zkrácenou na 6 s). Jde o výukový master, ne bezztrátový originál ani finální videonávod. `remux.mkv` vznikl kopírováním zakódovaných stop, `web-720.webm` překódováním na VP9/Opus a 720p. Výřezy PNG jsou ze stejné oblasti v čase 3 s. Stažení souborů pro VLC je možné přímo z lekce. MKV nemusí přehrát každý prohlížeč, proto je k dispozici jako stažitelný soubor. Metadatový JSON obsahuje skutečné hodnoty FFprobe; chybějící video bitrate je null.

`docs/MEDIA-PROMPTS.md`: katalog 11 připravených mediálních bloků. Tři dodané ukázky v `media/video/` odpovídají VL-23, SO-02 a VL-25. Další soubory ukládej pod přesným názvem do `media/images/` nebo `media/video/`; při načtení se zobrazí automaticky. VL-24 a finální screenshoty zatím chybí. Snímky SC musí být skutečné a anonymizované.

## Další dokumenty
- `docs/METODIKA.md`: plán výuky, klíč testu, kritéria hodnocení, zdroje.
- `docs/OVERENI.md`: výsledky ověření a omezení.
- `docs/media-metadata.json`: naměřené vlastnosti souborů.

Lekce nic nepublikuje ani neodesílá. Skutečné zveřejnění je samostatný krok vyžadující kontrolu učitelem, oprávnění a vhodný účet.
