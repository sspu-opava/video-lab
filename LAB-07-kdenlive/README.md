# VIDEO-LAB 07 — Kdenlive: základy střihu

Samostatná výuková aplikace pro 3–4 vyučovací hodiny. Rozbal celou složku, otevři `index.html` v Edge, Chrome nebo Firefoxu. Doporučené spuštění z kořene složky:

```cmd
python -m http.server 8000
```

Otevři http://localhost:8000. K aplikaci není nutný internet, žádné závislosti ani registrace; odkazy na oficiální dokumentaci jsou volitelné. Pro praktikum nainstaluj Kdenlive a VLC. Webové modely neovládají skutečný Kdenlive.

## Obsah
- EX-01 BIN LAB: výběr skutečných klipů a samostatných komentářů.
- EX-02 ZONE LAB: In/Out, výpočet délky zóny (25 fps, Out výhradní), náhled zóny.
- EX-03 EDIT LAB: jednostopá časová osa, split, trim, ripple trim, slip, lift, extract, append, undo, TSV.
- EX-04 OPERATION LAB: model Insert, Overwrite, Lift, Extract, Normal.
- EX-05 TRACK LAB: složení V1, V2, V3, průhlednost a titulky.
- EX-06 TRANSITION LAB: přímý střih, prolnutí, stírání, přes černou, časování.
- EX-07 AUDIO LAB: smíchání skutečného komentáře a hudby, dB, fade, clipping, WAV 24 kHz mono.
- EX-08 STORY LAB: sestavování a přehrávání šesti modelových klipů.
- 15 testových úloh, checklist, protokol, JSON záloha.

## Média
`media/clips` obsahuje 6 animovaných zdrojových videí, 6 komentářů, 42s referenční film, SRT/VTT a více-stopý MKV z LAB 05. `media/audio` obsahuje hudbu a ruch. Zdroje jsou vytvořené programově v předchozích lekcích; komentáře jsou syntetické, hudební podklad původní syntetický. Nejde o záběry z komerčních filmů. Klipy jsou bez zvuku, samostatné komentáře přidej na A1. Pro přípravu vlastního filmu použij také materiály z LAB 02–06.

`docs/MEDIA-PROMPTS.md`: katalog 18 mediálních bloků, 6 videí, 3 infografiky, 9 autentických screenshotů. Ulož hotové soubory do `media/video/ID.mp4`, `media/images/ID.png`. Symbolický blok při úspěšném načtení zmizí. JB-20 až JB-23 využívají JB-REF z LAB 03. K rozhraní editoru použij skutečné screenshoty, nikoli generované makety.

## Výstupy
- LAB-07-strihovy-plan.tsv: plán v celočíselných snímcích, nikoli importní formát Kdenlive.
- LAB-07-mix.wav: sedmisekundový mix PCM 24 kHz/16 bit/mono.
- LAB-07-protokol.md: výsledky, střihový plán, checklist a hodnocení.
- LAB-07-zaloha.json: přenosný stav plánu a poznámek.

Stav se ukládá do localStorage, pokud jej prohlížeč povolí. Pravidelně exportuj JSON; v jiném prohlížeči jej načti ručně. Stav nezahrnuje všechny přechodné ovládací hodnoty simulátorů. Zdroje zůstávají nedotčeny. Přehrávání střihového plánu je orientační, obrazové náhledy nejsou renderem, model nerozšiřuje úpravy na jiné stopy. Mezery na konci za posledním klipem se do délky modelu nepočítají.

Viz `docs/METODIKA.md`, `docs/ZDROJE.md`, `docs/OVERENI.md` a `docs/media-metadata.json`.
