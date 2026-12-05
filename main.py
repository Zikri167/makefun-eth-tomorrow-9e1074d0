import os


def build_entry():
    call = "ETH falls to $1195 Sunday 6 Dec 2026."
    flush_rebuild = (
        "~$1310 off $1243, 5 Dec flushed ~$201m, 88% long, "
        "OI ~-10%; buyers rebuilt >4:1 long paying 11% APR funding; "
        "bounces are exit inventory."
    )
    liquidity = (
        "Sunday: no ETF bid after ~$70m left 4 Dec; "
        "thin book vs -$509m taker CVD."
    )
    cascade = (
        "Break $1273-1280: liquidations, bids pull, $1243 breaks "
        "into ~$61m $1169-1203, largest ~$1200; clearing exhausts "
        "forced selling into waiting spot bids—cascade dies at "
        "$1195, center of mass."
    )
    invalidation = (
        "Wrong only on 1H close >$1383, reclaiming 5 Dec midday "
        "breakdown shelf ($1383.45 Hyperliquid/$1378.53 Binance "
        "liquidations); dip-buyer defense breaks cascade."
    )
    parts = [call, flush_rebuild, liquidity, cascade, invalidation]
    return " ".join(parts)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = build_entry()
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
