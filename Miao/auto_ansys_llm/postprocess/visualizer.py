from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


def plot_deformed_bar(run_dir: str, scale: float = 1.0) -> str:
    run_path = Path(run_dir)
    csv_path = run_path / "nodal_results.csv"

    if not csv_path.exists():
        raise FileNotFoundError(f"Nodal results CSV not found: {csv_path}")

    df = pd.read_csv(csv_path)
    df = df.sort_values("x").reset_index(drop=True)

    x0 = df["x"].to_numpy()
    y0 = df["y"].to_numpy()

    xd = df["x"].to_numpy() + scale * df["ux"].to_numpy()
    yd = df["y"].to_numpy() + scale * df["uy"].to_numpy()

    plt.figure(figsize=(8, 4))
    plt.plot(x0, y0, marker="o", label="Undeformed")
    plt.plot(xd, yd, marker="o", label="Deformed")
    plt.xlabel("X position (m)")
    plt.ylabel("Y position (m)")
    plt.title("Bar deformation")
    plt.legend()
    plt.grid(True)

    out_path = run_path / "deformed_bar.png"
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()

    return str(out_path)


def plot_displacement_curve(run_dir: str) -> str:
    run_path = Path(run_dir)
    csv_path = run_path / "nodal_results.csv"

    if not csv_path.exists():
        raise FileNotFoundError(f"Nodal results CSV not found: {csv_path}")

    df = pd.read_csv(csv_path)
    df = df.sort_values("x").reset_index(drop=True)

    plt.figure(figsize=(8, 4))
    plt.plot(df["x"], df["ux"], marker="o")
    plt.xlabel("X position (m)")
    plt.ylabel("UX displacement (m)")
    plt.title("Axial displacement distribution")
    plt.grid(True)

    out_path = run_path / "ux_distribution.png"
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()

    return str(out_path)