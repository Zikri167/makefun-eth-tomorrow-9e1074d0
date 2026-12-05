import os


def build_entry():
    call = "ETH falls to $1,195 tomorrow, Sunday 6 December 2026."
    positioning = (
        "Near $1,290 after the $1,243 flush, dip buyers are long over 4-to-1 "
        "on OKX and pay 11% APR funding on losing positions, making "
        "bounces exit inventory, not conviction."
    )
    liquidity = (
        "Sunday removes the U.S. ETF bid after $70 million left on 4 December, "
        "leaving a thin book against -$509 million taker CVD."
    )
    cascade = (
        "Slipping through $1,273-$1,280 liquidates the first long cluster; "
        "bids pull, $1,243 breaks, and forced selling cascades into the "
        "larger $1,169-$1,203 cluster."
    )
    invalidation = (
        "Wrong on an hourly close above $1,415 reclaiming the 4 December "
        "breakdown shelf."
    )
    parts = [call, positioning, liquidity, cascade, invalidation]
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
