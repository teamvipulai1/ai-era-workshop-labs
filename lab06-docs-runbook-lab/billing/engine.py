import datetime
from decimal import Decimal, ROUND_HALF_UP

GST_RATE = Decimal("0.18")

PLANS = {
    "starter": Decimal("999"),
    "team": Decimal("4999"),
    "enterprise": Decimal("19999"),
}


def monthly_price(plan, seats, discount_pct=0):
    if plan not in PLANS:
        raise KeyError(plan)
    if seats < 1:
        raise ValueError("seats >= 1")
    base = PLANS[plan] * seats
    if discount_pct:
        base = base * (Decimal(100 - discount_pct) / 100)
    gst = base * GST_RATE
    return (base + gst).quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def prorate(plan, seats, start_date, discount_pct=0):
    d = datetime.date.fromisoformat(start_date)
    days_in_month = (datetime.date(d.year + (d.month == 12), (d.month % 12) + 1, 1)
                     - datetime.date(d.year, d.month, 1)).days
    remaining = days_in_month - d.day + 1
    full = monthly_price(plan, seats, discount_pct)
    return (full * remaining / days_in_month).quantize(
        Decimal("1"), rounding=ROUND_HALF_UP)


class Charger:
    def __init__(self, gateway, ledger):
        self.gateway = gateway
        self.ledger = ledger

    def charge(self, account_id, amount):
        last_err = None
        for _ in range(3):
            try:
                ref = self.gateway.debit(account_id, amount)
                self.ledger.append({"account": account_id, "amount": str(amount),
                                    "ref": ref, "status": "ok"})
                return ref
            except ConnectionError as e:
                last_err = e
        self.ledger.append({"account": account_id, "amount": str(amount),
                            "ref": None, "status": "failed",
                            "error": str(last_err)})
        return None
