# ARA 1814 · Currency Trip Calculator

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="72" alt="logo">

**The rate you actually get, after every fee.**

Trilingual interface (English default, Português, Español) with a visible EN/PT/ES selector and the preference saved in `localStorage`.

## What it does

Travel money converter with fees and a cash/card split: effective rate after percentage and fixed fees, net amount in hand, per-day money and cash-only vs. card-only vs. split scenarios.

## Demo (deterministic, offline, fictional data)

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

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## How to run

Requires Python 3.11+. The server binds only to `127.0.0.1:18140` — no account, no telemetry, no external network, zero dependencies (standard library only).

```console
./bin/ara1814 demo
./bin/ara1814 convert exemplo/cambio.json
./bin/ara1814 grafico assets/grafico.svg
./bin/ara1814 serve   # http://127.0.0.1:18140
make check
```

## API (local only)

- `GET /api/health` → `{"ok":true,"agente":"ara1814","porta":18140}`
- `GET /api/demo` → deterministic demo result as JSON
- `POST /api/convert` → JSON body like `exemplo/cambio.json`, JSON result

## Tests

```console
make check
```

Core logic, the trilingual dictionaries (same key set in EN/PT/ES), the linked READMEs, the deterministic demo and the chart diff are all covered.

## Privacy

Everything runs on your machine. Inputs are computed in memory and never sent anywhere; there is no account, telemetry, CDN or external request.

## Honest limits

Honest limits: you type the rate and fees yourself — nothing is fetched live, and real quotes change by the minute. This is arithmetic, not financial advice; confirm with your bank or exchange house.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
