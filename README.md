# Google vysledky

Aplikace s jednim vstupnim polem: zadate klicove slovo a stahnete vysledky
prirozeneho vyhledavani z 1 strany Googlu ve JSONu.
Vysledky ziskava pres SerpApi.

Online: https://mozna-test.onrender.com/
(aplikace bezi na Render.com zdarma, prvni nacteni muze trvat asi minutu)

## Spusteni lokalne

Nejdriv je nutne vytvorit vlastni API klic na https://serpapi.com (registrace).

```
pip install -r requirements.txt
$env:SERPAPI_KEY="vas_klic"
flask run
```

Pak otevrete http://127.0.0.1:5000

## Testy

```

pytest
```