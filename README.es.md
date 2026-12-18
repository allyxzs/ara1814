# ARA 1814 · Currency Trip Calculator

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="72" alt="logo">

**El tipo de cambio que realmente recibes, tras cada comisión.**

Interfaz trilingüe (inglés por defecto, portugués, español) con selector EN/PT/ES visible y preferencia guardada en `localStorage`.

## Qué hace

Conversor de dinero de viaje con comisiones y división efectivo/tarjeta: tipo efectivo tras comisiones porcentuales y fijas, importe neto en mano, dinero por día y escenarios solo efectivo vs. solo tarjeta vs. dividido.

## Demo (determinista, sin conexión, datos ficticios)

```console
$ ./bin/ara1814 demo
{
  "amount": 2000.0,
  "quotedRate": 5.4,
  "cashPct": 40.0,
  "days": 10.0,
  "cashPart": 800.0,
  "cardPart": 1200.0,
  "cashNet": 4131.0,
  "cardNet": 6408.72,
  "net": 10539.72,
  "gross": 10800.0,
  "totalFees": 260.28,
  "effectiveRate": 5.2699,
  "feeDragPct": 2.41,
  "perDay": 1053.97,
  "scenarios": {
    "cashOnly": 10449.0,
    "cardOnly": 10681.2,
    "split": 10539.72
  },
  "verdict": "card",
  "recommendations": [
    "cash",
    "ok"
  ]
}
```

## Captura

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutar

Requiere Python 3.11+. El servidor escucha solo en `127.0.0.1:18140` — sin cuenta, sin telemetría, sin red externa, cero dependencias (solo biblioteca estándar).

```console
./bin/ara1814 demo
./bin/ara1814 convert exemplo/cambio.json
./bin/ara1814 grafico assets/grafico.svg
./bin/ara1814 serve   # http://127.0.0.1:18140
make check
```

## API (solo local)

- `GET /api/health` → `{"ok":true,"agente":"ara1814","porta":18140}`
- `GET /api/demo` → deterministic demo result as JSON
- `POST /api/convert` → JSON body like `exemplo/cambio.json`, JSON result

## Pruebas

```console
make check
```

Core logic, the trilingual dictionaries (same key set in EN/PT/ES), the linked READMEs, the deterministic demo and the chart diff are all covered.

## Privacidad

Todo funciona en tu máquina. Las entradas se calculan en memoria y nunca se envían a ningún sitio; no hay cuenta, telemetría, CDN ni peticiones externas.

## Límites honestos

Límites honestos: tú escribes el tipo y las comisiones — nada se busca en vivo, y las cotizaciones reales cambian cada minuto. Esto es aritmética, no asesoramiento financiero; confírmalo con tu banco o casa de cambio.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
