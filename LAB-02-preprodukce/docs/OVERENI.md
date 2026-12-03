# Ověření LAB 02

- JavaScript: syntaktická kontrola `node --check`.
- Chromium/Playwright: v paměti vložené HTML, CSS a JavaScript; původní SVG pro test vložena jako data URI. Všechny testy bez neobsloužených JS výjimek.
- Ověřeno: 60 s výchozí stopáž, změna cíle a přetečení řeči, přidání bloku, správné seřazení šesti karet, start a zastavení animatiku, přidání záběru a jeho označení, překročení dostupného času, checklist, test 0/12 a 12/12, export MD a JSON, import JSON, přepnutí motivu, mobilní menu a nepřetékající stránka na 390 px.
- Ukládání: ověřen zápis serializovaného stavu přes testovací náhradu localStorage. Skutečné trvalé uložení po zavření prohlížeče nebylo ověřeno.
- Přímé otevření file:// i pokus o navigaci na zachycenou HTTP(S) adresu byly zablokovány bezpečnostní politikou testovacího prohlížeče. Proto nebylo možné ověřit načtení z distribučních cest ani doplnění reálného videa. SVG jsou součástí balíku; chybějící volitelná média mají symbolické bloky.
- Grafická kontrola: desktop 1440 × 1000 v tmavém režimu, mobil 390 × 844 ve světlém režimu. Shot list se na mobilu posouvá vodorovně uvnitř tabulky.
