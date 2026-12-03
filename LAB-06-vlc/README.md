# VIDEO-LAB 06 – VLC: Video pod lupou

Samostatná výuková lekce. Rozbal složku a otevři `index.html`. Pro spolehlivější přehrávání, PNG export a lokální ukládání doporučujeme spustit v této složce `python -m http.server 8000` a otevřít `http://localhost:8000`. Nejsou potřeba knihovny ani účet. Internet slouží pouze k otevření odkazů na dokumentaci. Skutečné praktické úkoly vyžadují VLC Media Player; webové modely neovládají VLC ani neprovádějí transkódování.

## Obsah

- 8 interaktivních laboratoří: Inspector, Playback, Frame, Stats, Track, Sync, Display, Convert.
- 15 testových úloh, 4 diagnostické situace, export protokolu MD a zálohy JSON, export opraveného SRT a PNG.
- 9 videí, 3 WAV stopy, 50 dekódovaných snímků, 2 PNG snímky, 2 SRT a jeden WebVTT.
- `docs/ZDROJE.md`: oficiální dokumentace VideoLAN 3.0 pro Windows/Linux. Nejde o ověření nainstalovaného VLC. Názvy se mohou v lokalizaci lišit.
- `docs/METODIKA.md`: plán výuky, klíč k testu, 20bodové hodnocení praktika.
- `docs/MEDIA-PROMPTS.md`: 12 mediálních bloků, z toho 8 autentických screenshotů, jedna animace a tři infografiky. Po vložení souborů pod stanoveným názvem stránka zobrazí médium, pokud ho prohlížeč dokáže načíst.
- `docs/media-metadata.json`: skutečné údaje FFprobe.
- `docs/OVERENI.md`: výsledky a limity kontroly.

Média pocházejí z předchozích lekcí VIDEO-LAB (programově vytvořené klipy a komentáře), nejde o filmové výřezy z komerčních filmů. Titulkový model používá záměrný posun +1,5 s. Browser nemusí podporovat všechny kontejnery; MKV otevři ve VLC. Zkoušej se sluchátky při nízké hlasitosti. Po obnově JSON lze znovu vyhodnotit uložené odpovědi v testu.
