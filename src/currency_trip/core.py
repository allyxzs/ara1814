"""Currency Trip Calculator core: fees + cash/card split arithmetic."""

def _r2(v):
    return round(v + 0.0, 2)

def convert(data):
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    amount = float(data.get("amount", 0))
    rate = float(data.get("rate", 0))
    fee_pct = float(data.get("feePct", 0))
    fixed_fee = float(data.get("fixedFee", 0))
    cash_pct = float(data.get("cashPct", 0))
    card_fee_pct = float(data.get("cardFeePct", 0))
    days = float(data.get("days", 0))
    if amount <= 0:
        raise ValueError("amount must be > 0")
    if rate <= 0:
        raise ValueError("rate must be > 0")
    if not (0 <= cash_pct <= 100):
        raise ValueError("cashPct must be between 0 and 100")
    if fee_pct < 0 or card_fee_pct < 0 or fixed_fee < 0:
        raise ValueError("fees must be >= 0")
    if days <= 0:
        raise ValueError("days must be > 0")

    def cash_net(part):
        if part <= 0:
            return 0.0
        return part * rate * (1 - fee_pct / 100) - fixed_fee * rate

    def card_net(part):
        return part * rate * (1 - card_fee_pct / 100)

    cash_part = amount * cash_pct / 100
    card_part = amount - cash_part
    cash = cash_net(cash_part)
    card = card_net(card_part)
    net = cash + card
    gross = amount * rate
    scenarios = {
        "cashOnly": _r2(cash_net(amount)),
        "cardOnly": _r2(card_net(amount)),
        "split": _r2(net),
    }
    best = max(scenarios, key=scenarios.get)
    verdict = {"cashOnly": "cash", "cardOnly": "card", "split": "split"}[best]
    fee_drag_pct = (gross - net) / gross * 100 if gross else 0
    recommendations = ["cash"]
    recommendations.append("fees" if fee_drag_pct > 3 else "ok")
    return {
        "amount": _r2(amount), "quotedRate": rate, "cashPct": cash_pct, "days": days,
        "cashPart": _r2(cash_part), "cardPart": _r2(card_part),
        "cashNet": _r2(cash), "cardNet": _r2(card), "net": _r2(net),
        "gross": _r2(gross), "totalFees": _r2(gross - net),
        "effectiveRate": round(net / amount, 4),
        "feeDragPct": _r2(fee_drag_pct), "perDay": _r2(net / days),
        "scenarios": scenarios, "verdict": verdict, "recommendations": recommendations,
    }

DEMO_INPUT = {"amount": 2000, "rate": 5.4, "feePct": 2.5, "fixedFee": 15,
              "cashPct": 40, "cardFeePct": 1.1, "days": 10}

def demo_result():
    return convert(dict(DEMO_INPUT))

def grafico_svg():
    r = demo_result()
    rows = [("Cash only", r["scenarios"]["cashOnly"]), ("Split 40/60", r["scenarios"]["split"]),
            ("Card only", r["scenarios"]["cardOnly"])]
    mx = max(v for _, v in rows) or 1
    body = ""
    for i, (name, v) in enumerate(rows):
        y = 250 + i * 62
        w = v / mx * 560
        body += (f'<text x="36" y="{y + 18}" fill="#e8eef7" font-size="17" font-family="sans-serif">{name}</text>'
                 f'<rect x="190" y="{y}" width="{w:.1f}" height="22" rx="10" fill="#a3e635"/>'
                 f'<text x="{200 + w:.1f}" y="{y + 17}" fill="#9fb0c3" font-size="14" font-family="sans-serif">{v}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 470">'
            f'<rect width="880" height="470" rx="18" fill="#0a101c"/>'
            f'<circle cx="440" cy="140" r="78" fill="none" stroke="#a3e635" stroke-width="5"/>'
            f'<line x1="440" y1="140" x2="492" y2="92" stroke="#a3e635" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="440" cy="140" r="10" fill="#a3e635"/>'
            f'<text x="36" y="46" fill="#e8eef7" font-size="24" font-weight="bold" font-family="sans-serif">ARA 1814 · Currency Trip Calculator</text>'
            f'<text x="36" y="74" fill="#a3e635" font-size="15" font-family="sans-serif">effective rate {r["effectiveRate"]} vs quoted {r["quotedRate"]} · net {r["net"]}</text>'
            f'{body}</svg>\n')
