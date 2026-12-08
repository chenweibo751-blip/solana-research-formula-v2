import os

ENTRY = (
    "07:00Z daily/Airflow: 1) Pyth SOL/USD+Jupiter price/liquidity, Helius whale/DEX swaps, "
    "Dune active-addr/fees, Birdeye token-vol, LunarCrush sentiment -> Postgres raw+ts. "
    "2) pandas 30d z-scores: flag |SOL24h|>5%/>2.5sd, DEXvol+80%, whale>$500k, "
    "stable-in>$20m, funding/OI split. 3) Claude flagged-only: catalyst+cited IDs, "
    "JSON{signal,conf,evidence,action}; drop uncited/conf<.6. 4) P1(2+signals) "
    "Telegram+PagerDuty now, P2 Slack 13:00 digest; dedupe hash(signal,day), 6h cooldown, "
    "<=5/day. 5) Backoff/cache; stale>15m mute+ops-page; cost-cap; score vs next-day "
    "return; fail loud, no auto-trade."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
