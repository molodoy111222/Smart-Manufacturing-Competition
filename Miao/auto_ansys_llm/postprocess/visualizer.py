from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401


def _load_nodal_df(run_dir: str) -> pd.DataFrame:
    run_path = Path(run_dir)
    csv_path = run_path / "nodal_results.csv"

    if not csv_path.exists():
        raise FileNotFoundError(f"Nodal results CSV not found: {csv_path}")

    df = pd.read_csv(csv_path)
    if df.empty:
        raise ValueError("Nodal results CSV is empty.")

    return df


def _load_profile_df(run_dir: str) -> pd.DataFrame:
    run_path = Path(run_dir)
    csv_path = run_path / "x_profile_results.csv"

    if not csv_path.exists():
        raise FileNotFoundError(f"Profile CSV not found: {csv_path}")

    df = pd.read_csv(csv_path)
    if df.empty:
        raise ValueError("Profile CSV is empty.")

    return df.sort_values("x").reset_index(drop=True)


def plot_3d_deformed_cloud(run_dir: str, scale: float = 50.0) -> str:
    df = _load_nodal_df(run_dir)
    run_path = Path(run_dir)

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")

    ax.scatter(df["x"], df["y"], df["z"], s=10, label="Undeformed")
    ax.scatter(
        df["x"] + scale * df["ux"],
        df["y"] + scale * df["uy"],
        df["z"] + scale * df["uz"],
        s=10,
        label="Deformed"
    )

    ax.set_title("3D deformed shape")
    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")
    ax.set_zlabel("Z (m)")
    ax.legend()

    out_path = run_path / "deformed_3d_cloud.png"
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()

    return str(out_path)


def plot_displacement_magnitude_cloud(run_dir: str) -> str:
    df = _load_nodal_df(run_dir)
    run_path = Path(run_dir)

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")

    sc = ax.scatter(df["x"], df["y"], df["z"], c=df["umag"], s=20)
    plt.colorbar(sc, ax=ax, shrink=0.7, label="Displacement magnitude (m)")

    ax.set_title("3D displacement magnitude")
    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")
    ax.set_zlabel("Z (m)")

    out_path = run_path / "displacement_magnitude_3d.png"
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()

    return str(out_path)


def plot_stress_distribution(run_dir: str) -> str:
    df = _load_profile_df(run_dir)
    run_path = Path(run_dir)

    plt.figure(figsize=(8, 4))
    plt.plot(df["x"], df["stress_mvp"], marker="o")
    plt.xlabel("X position (m)")
    plt.ylabel("Axial stress (Pa)")
    plt.title("Axial stress distribution")
    plt.grid(True)

    out_path = run_path / "stress_distribution.png"
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()

    return str(out_path)


def plot_strain_distribution(run_dir: str) -> str:
    df = _load_profile_df(run_dir)
    run_path = Path(run_dir)

    plt.figure(figsize=(8, 4))
    plt.plot(df["x"], df["strain_mvp"], marker="o")
    plt.xlabel("X position (m)")
    plt.ylabel("Axial strain")
    plt.title("Axial strain distribution")
    plt.grid(True)

    out_path = run_path / "strain_distribution.png"
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()

    return str(out_path)


def plot_ux_profile(run_dir: str) -> str:
    df = _load_profile_df(run_dir)
    run_path = Path(run_dir)

    plt.figure(figsize=(8, 4))
    plt.plot(df["x"], df["ux"], marker="o")
    plt.xlabel("X position (m)")
    plt.ylabel("Mean UX displacement (m)")
    plt.title("Axial displacement distribution")
    plt.grid(True)

    out_path = run_path / "ux_distribution.png"
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()

    return str(out_path)