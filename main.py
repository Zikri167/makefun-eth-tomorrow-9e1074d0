import os


def build_entry():
    call = "ETH falls to $1,195 tomorrow, Sunday 6 December 2026."
    flush_rebuild = (
        "Near $1,310 off the $1,243 low, 5 Dec saw ~$201m liquidations, "
        "88% longs, open interest ~-10%; dip buyers then rebuilt "
        ">4-to-1 long on OKX at 11% APR funding."
    )
    implication = (
        "Forced sellers are not exhausted: flushed longs gave way to "
        "trapped longs, so bounces are exit inventory."
    )
    liquidity = (
        "Sunday has no U.S. ETF bid after ~$70m left 4 Dec; "
        "thin book vs -$509m taker CVD."
    )
    cascade = (
        "Through $1,273-$1,280 the rebuilt cluster liquidates, "
        "bids pull, $1,243 breaks, cascading into $1,169-$1,203."
    )
    invalidation = (
        "Wrong only on an hourly close above $1,380, "
        "a held reclaim breaking the cascade."
    )
    parts = [call, flush_rebuild, implication, liquidity, cascade, invalidation]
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
