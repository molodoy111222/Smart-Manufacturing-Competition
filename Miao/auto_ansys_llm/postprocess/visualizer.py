from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import pyvista as pv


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


def _round_coords(df: pd.DataFrame, decimals: int = 6) -> pd.DataFrame:
    df = df.copy()
    df["xg"] = df["x"].round(decimals)
    df["yg"] = df["y"].round(decimals)
    df["zg"] = df["z"].round(decimals)
    return df


def _build_structured_grid(run_dir: str, decimals: int = 6) -> pv.StructuredGrid:
    df = _load_nodal_df(run_dir)
    df = _round_coords(df, decimals=decimals)

    x_vals = np.sort(df["xg"].unique())
    y_vals = np.sort(df["yg"].unique())
    z_vals = np.sort(df["zg"].unique())

    nx, ny, nz = len(x_vals), len(y_vals), len(z_vals)

    if nx * ny * nz != len(df):
        raise ValueError(
            f"Rounded grid still not structured. "
            f"nx={nx}, ny={ny}, nz={nz}, nx*ny*nz={nx*ny*nz}, node_count={len(df)}"
        )

    X, Y, Z = np.meshgrid(x_vals, y_vals, z_vals, indexing="ij")
    grid = pv.StructuredGrid(X, Y, Z)

    df_indexed = df.set_index(["xg", "yg", "zg"]).sort_index()

    def _field_to_grid(field_name: str):
        field_values = np.empty((nx, ny, nz), dtype=float)

        for i, xv in enumerate(x_vals):
            for j, yv in enumerate(y_vals):
                for k, zv in enumerate(z_vals):
                    row = df_indexed.loc[(xv, yv, zv)]
                    if isinstance(row, pd.DataFrame):
                        row = row.iloc[0]
                    field_values[i, j, k] = float(row[field_name])

        return field_values.ravel(order="F")

    grid["ux"] = _field_to_grid("ux")
    grid["uy"] = _field_to_grid("uy")
    grid["uz"] = _field_to_grid("uz")
    grid["umag"] = _field_to_grid("umag")

    if "seqv" in df.columns and not df["seqv"].isna().all():
        grid["seqv"] = _field_to_grid("seqv")

    return grid


def _build_deformed_grid(grid: pv.StructuredGrid, scale: float = 50.0) -> pv.StructuredGrid:
    deformed = grid.copy()
    pts = deformed.points.copy()

    pts[:, 0] += scale * deformed["ux"]
    pts[:, 1] += scale * deformed["uy"]
    pts[:, 2] += scale * deformed["uz"]

    deformed.points = pts
    return deformed


def _make_plotter():
    plotter = pv.Plotter(off_screen=True, window_size=(1600, 1000))
    plotter.set_background("white")
    return plotter


def plot_ansys_style_displacement(run_dir: str, scale: float = 50.0) -> str:
    run_path = Path(run_dir)
    grid = _build_structured_grid(run_dir, decimals=6)
    deformed = _build_deformed_grid(grid, scale=scale)
    surface = deformed.extract_surface()

    plotter = _make_plotter()
    plotter.add_mesh(
        surface,
        scalars="umag",
        cmap="jet",
        show_edges=True,
        edge_color="black",
        line_width=0.5,
        smooth_shading=False,
        scalar_bar_args={"title": "Displacement (m)"},
    )
    plotter.view_isometric()
    plotter.add_axes()

    out_path = run_path / "ansys_style_displacement.png"
    plotter.screenshot(str(out_path))
    plotter.close()
    return str(out_path)


def plot_ansys_style_ux(run_dir: str, scale: float = 50.0) -> str:
    run_path = Path(run_dir)
    grid = _build_structured_grid(run_dir, decimals=6)
    deformed = _build_deformed_grid(grid, scale=scale)
    surface = deformed.extract_surface()

    plotter = _make_plotter()
    plotter.add_mesh(
        surface,
        scalars="ux",
        cmap="jet",
        show_edges=True,
        edge_color="black",
        line_width=0.5,
        smooth_shading=False,
        scalar_bar_args={"title": "UX (m)"},
    )
    plotter.view_isometric()
    plotter.add_axes()

    out_path = run_path / "ansys_style_ux.png"
    plotter.screenshot(str(out_path))
    plotter.close()
    return str(out_path)


def plot_ansys_style_stress(run_dir: str, scale: float = 50.0) -> str:
    run_path = Path(run_dir)
    grid = _build_structured_grid(run_dir, decimals=6)

    if "seqv" not in grid.array_names:
        raise ValueError("No equivalent stress (seqv) data found in nodal results.")

    deformed = _build_deformed_grid(grid, scale=scale)
    surface = deformed.extract_surface()

    plotter = _make_plotter()
    plotter.add_mesh(
        surface,
        scalars="seqv",
        cmap="jet",
        show_edges=True,
        edge_color="black",
        line_width=0.5,
        smooth_shading=False,
        scalar_bar_args={"title": "Equivalent Stress (Pa)"},
    )
    plotter.view_isometric()
    plotter.add_axes()

    out_path = run_path / "ansys_style_stress.png"
    plotter.screenshot(str(out_path))
    plotter.close()
    return str(out_path)


def plot_ansys_style_xmax_surface(run_dir: str, field: str = "umag", scale: float = 50.0) -> str:
    run_path = Path(run_dir)
    grid = _build_structured_grid(run_dir, decimals=6)
    deformed = _build_deformed_grid(grid, scale=scale)
    surface = deformed.extract_surface()

    if field not in surface.array_names:
        raise ValueError(f"Field '{field}' not found on extracted surface.")

    x_max = surface.bounds[1]
    tol = max(abs(x_max) * 1e-6, 1e-12)

    pts = surface.points
    mask = np.isclose(pts[:, 0], x_max, atol=tol)

    if not np.any(mask):
        raise ValueError("No surface points found on x_max face.")

    face_surface = surface.extract_points(mask, adjacent_cells=True)

    plotter = _make_plotter()
    plotter.add_mesh(
        face_surface,
        scalars=field,
        cmap="jet",
        show_edges=True,
        edge_color="black",
        line_width=0.5,
        smooth_shading=False,
        scalar_bar_args={"title": field},
    )
    plotter.view_yz()

    out_path = run_path / f"ansys_style_xmax_{field}.png"
    plotter.screenshot(str(out_path))
    plotter.close()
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
    plt.savefig(out_path, dpi=180)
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
    plt.savefig(out_path, dpi=180)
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
    plt.savefig(out_path, dpi=180)
    plt.close()
    return str(out_path)