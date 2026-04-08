import matplotlib.pyplot as plt

def save_basic_plots(df, out_dir: str) -> list[str]:
    from pathlib import Path

    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    outputs = []

    plt.figure(figsize=(7, 5))
    plt.hist(df["umag"], bins=30)
    plt.title("Displacement Magnitude Histogram")
    plt.xlabel("umag")
    plt.ylabel("count")
    p1 = out_dir / "umag_hist.png"
    plt.tight_layout()
    plt.savefig(p1, dpi=300)
    plt.close()
    outputs.append(str(p1))

    if "seqv" in df.columns and df["seqv"].notna().any():
        plt.figure(figsize=(7, 5))
        plt.hist(df["seqv"].dropna(), bins=30)
        plt.title("Von Mises Stress Histogram")
        plt.xlabel("seqv")
        plt.ylabel("count")
        p2 = out_dir / "seqv_hist.png"
        plt.tight_layout()
        plt.savefig(p2, dpi=300)
        plt.close()
        outputs.append(str(p2))

    return outputs