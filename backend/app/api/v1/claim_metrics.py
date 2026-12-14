
from decimal import Decimal


def calculate_claim_metrics(claims: list[dict]) -> dict:
    total_claims = len(claims)
    approved = 0
    rejected = 0
    pending = 0
    total_amount = Decimal("0")

    for claim in claims:
        status = str(claim.get("status", "")).lower()

        if status == "approved":
            approved += 1
        elif status == "rejected":
            rejected += 1
        elif status == "pending":
            pending += 1

        total_amount += Decimal(str(claim.get("amount", 0)))

    return {
        "total_claims": total_claims,
        "approved": approved,
        "rejected": rejected,
        "pending": pending,
        "total_amount": float(total_amount),
    }


def get_claim_approval_rate(metrics: dict) -> float:
    total = metrics.get("total_claims", 0)

    if total == 0:
        return 0.0

    return round(metrics.get("approved", 0) / total * 100, 2)
