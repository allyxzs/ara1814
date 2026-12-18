# ARA 1814 · Currency Trip Calculator

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="72" alt="logo">

**A cotação que você realmente recebe, depois de cada taxa.**

Interface trilíngue (inglês padrão, português, espanhol) com seletor EN/PT/ES visível e preferência salva em `localStorage`.

## O que faz

Conversor de dinheiro de viagem com taxas e divisão dinheiro/cartão: cotação efetiva depois das taxas percentuais e fixas, valor líquido na mão, dinheiro por dia e cenários só dinheiro vs. só cartão vs. dividido.

## Demo (determinística, offline, dados fictícios)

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

## Print

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

Requer Python 3.11+. O servidor escuta só em `127.0.0.1:18140` — sem conta, sem telemetria, sem rede externa, zero dependências (só biblioteca padrão).

```console
./bin/ara1814 demo
./bin/ara1814 convert exemplo/cambio.json
./bin/ara1814 grafico assets/grafico.svg
./bin/ara1814 serve   # http://127.0.0.1:18140
make check
```

## API (só local)

- `GET /api/health` → `{"ok":true,"agente":"ara1814","porta":18140}`
- `GET /api/demo` → deterministic demo result as JSON
- `POST /api/convert` → JSON body like `exemplo/cambio.json`, JSON result

## Testes

```console
make check
```

Core logic, the trilingual dictionaries (same key set in EN/PT/ES), the linked READMEs, the deterministic demo and the chart diff are all covered.

## Privacidade

Tudo roda na sua máquina. As entradas são calculadas em memória e nunca enviadas a lugar nenhum; não há conta, telemetria, CDN nem requisição externa.

## Limites honestos

Limites honestos: você digita a cotação e as taxas — nada é buscado ao vivo, e cotações reais mudam a cada minuto. Isto é aritmética, não recomendação financeira; confirme com seu banco ou casa de câmbio.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
