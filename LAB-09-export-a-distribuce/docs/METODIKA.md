# Metodika – LAB 09 Export a distribuce

## Výsledky učení a předpoklady
Žák rozliší projekt, master a distribuční kopii; volí exportní parametry podle cíle; porovná ztrátovou kompresi na identickém zdroji; rozliší remux od transkódování; odhadne velikost a dobu přenosu; připraví metadata, titulky a kontrolní protokol. Navazuje na LAB 01 (parametry), LAB 02 (scénář), LAB 05–08 (záznam a postprodukce). Předem zajistěte aplikace Kdenlive, VLC, HandBrake, případně MediaInfo. Pro praktikum postačí technický master z balíku.

## Doporučený harmonogram (3–4 × 45 min)
1. Renderování a exportní profil, výpočty (30 min); ukázka Kdenlive (15 min).
2. Kompresní pokus, rozbor výřezů, HandBrake (35 min); remux a transkódování (10 min).
3. Praktické měření výstupů, velikost a přenos (20 min); publikační karta, SRT, kontrola práv (25 min).
4. Dokončení vlastního projektu, test, peer review a odevzdání (45 min; lze zadat samostatně).

## Očekávaná pozorování
- EX-01: 12–42 s znamená 30 s, 750 snímků při 25 fps, 1500 při 50 fps. Konec musí následovat za začátkem.
- EX-02: 1080p 25 fps orientačně 8 Mbit/s pro YouTube SDR; 50 fps orientačně 12 Mbit/s. Zachování zdrojové FPS je obvykle žádoucí. U 4K volíme 40/60 Mbit/s jako střed doporučených rozsahů 35–45/53–68 Mbit/s. LMS a master jsou výukové návrhy, nikoli normy.
- EX-03: všechny kompresní klipy mají 1920 × 1080, 25 fps, délku 6 s, H.264, bez zvuku. Cíle 0,3/1/4 Mbit/s nejsou přesná měření; naměřené obrazové toky jsou 0,321/1,076/4,004 Mbit/s. Pozorujte hrany, bloky, struktury a jemné gradienty. Referenční klip už je komprimovaný. Při dalším pokusu neměňte nastavení mimo sledovaný parametr. CQ/RF testujte odděleně; k dosažení stejné kvality mohou složité scény vyžadovat více dat.
- EX-04: MP4 a MKV mají shodné kodeky H.264/AAC a shodný hash dekódovaného obrazu. Režie, časové značky a kontejnerové údaje se mohou lišit. WebM mění kodek i rozlišení, není tedy izolovaným testem VP9 vůči H.264. Zkuste remux v OBS (MKV → MP4) u kompatibilních stop.
- EX-05: 5 min, 8 Mbit/s + 192 kbit/s ≈ 307,2 MB. Při uploadu 10 Mbit/s je ideální přenos 245,76 s (4,096 min), bez režie. Limit 250 MB je překročen; při 5% rezervě je max. obrazový tok asi 6,141 Mbit/s. Zvažte čitelnost textu.
- EX-06: neveřejné video není soukromé; odkazy lze šířit. Veřejná publikace není podmínkou splnění. Výběr publika a přiznání realistického AI obsahu se řídí pravidly YouTube. U žáků nevyžadujte vlastní účty ani veřejný upload.
- EX-07: SRT používá číslování a čas ve formátu HH:MM:SS,mmm. Neplatné a překrývající se intervaly se neexportují; synchronizaci proti vlastnímu videu žák ověří v editoru nebo přehrávači.
- EX-08: odškrtnutý checklist není automatické povolení k publikaci. Sledujte i licence, osobní údaje, souhlasy a přesnost výukového obsahu.

## Kontrolní test – klíč
1 B; 2 A; 3 B; 4 A+B; 5 B; 6 A+C; 7 A; 8 B; 9 C; 10 A; 11 A+B; 12 B; 13 A; 14 A+B; 15 B. Každá úloha 1 bod; vícevýběr bez dílčích bodů. 12/15 = 80 %.

## Praktické hodnocení (20 bodů)
| Kritérium | Max. |
|---|---:|
| Master a distribuce, správné profily a zachování nativní FPS | 4 |
| Kontrolovaný kompresní pokus, naměřené hodnoty a interpretace | 4 |
| Ověření výsledného obrazu, zvuku, synchronizace a čitelnosti | 4 |
| SRT, náhled, publikační karta a popis zdrojů | 4 |
| Soukromí, licence, AI označení a zdůvodnění volby viditelnosti | 4 |

Hodnocení: 4 = úplné a věcně správné; 3 = drobné nedostatky; 2 = částečné; 1 = minimální; 0 = chybí. Nehodnoťte skutečné zveřejnění ani počet zhlédnutí.

## Dokumentace (ověřeno při přípravě)
- Kdenlive: https://docs.kdenlive.org/cs/exporting/render.html
- HandBrake: https://handbrake.fr/docs/en/latest/technical/video-cq-vs-abr.html
- FFmpeg: https://ffmpeg.org/ffmpeg.html
- YouTube – doporučené nastavení: https://support.google.com/youtube/answer/1722171
- YouTube – nahrávání: https://support.google.com/youtube/answer/57407
- YouTube – viditelnost: https://support.google.com/youtube/answer/157177
- YouTube – AI obsah: https://support.google.com/youtube/answer/14328491

Rozhraní, doporučení a podmínky platforem se mohou měnit. Snímky pořizujte podle konkrétních verzí na školních počítačích.
