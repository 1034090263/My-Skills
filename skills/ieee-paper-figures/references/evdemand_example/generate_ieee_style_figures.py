"""IEEE-transactions-style versions of the paper's result figures.

Reads the same frozen JSON outputs as ``preview_ncomms_robustness_template.py``
and ``generate_nature_main_figures.py``; writes ``*_ieee.{pdf,png}`` alongside
the existing figures without overwriting them.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "outputs" / "formal_causal"
OUT = ROOT / "paper" / "ieee_isgt_asia_2026" / "figures"
SEEDS = (2026, 2027, 2028, 2029, 2030)

BLUE = "#0033CC"
RED = "#E3121B"
GREEN = "#118C11"
MAGENTA = "#C000C0"
BLACK = "#000000"
GRID = "#9A9A9A"


def apply_style() -> None:
    mpl.rcParams.update({
        "font.family": "serif",
        # Nimbus Roman is OTF/CFF and embeds with a font-type mismatch; Liberation Serif is a
        # TrueType Times New Roman metric clone.
        "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 8,
        "axes.labelsize": 8,
        "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5,
        "legend.fontsize": 7,
        "axes.linewidth": 0.8,
        "axes.edgecolor": BLACK,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.top": True,
        "ytick.right": True,
        "xtick.major.size": 3.0,
        "ytick.major.size": 3.0,
        "xtick.major.width": 0.7,
        "ytick.major.width": 0.7,
        "axes.grid": True,
        "grid.color": GRID,
        "grid.linestyle": (0, (3, 3)),
        "grid.linewidth": 0.45,
        "grid.alpha": 0.8,
        "axes.axisbelow": True,
        "legend.frameon": True,
        "legend.fancybox": False,
        "legend.edgecolor": BLACK,
        "legend.framealpha": 1.0,
        "patch.linewidth": 0.7,
        "hatch.linewidth": 0.6,
        "lines.linewidth": 1.0,
        "savefig.dpi": 600,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.02,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def dqn_mean(payload: dict, metric: str) -> float:
    return float(np.mean([v[metric]["mean"] for k, v in payload["aggregate"].items()
                          if k.startswith("dqn_seed_")]))


def method_mean(payload: dict, method: str, metric: str) -> float:
    return float(payload["aggregate"][method][metric]["mean"])


def sensitivity_family(name: str) -> str:
    if name.startswith(("capacity", "hotspot")):
        return "Demand / capacity"
    if name.startswith(("energy", "initial_soc", "power", "reserve")):
        return "Vehicle"
    return "Mobility"


def save(fig: plt.Figure, stem: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for suffix in ("pdf", "png"):
        fig.savefig(OUT / f"{stem}.{suffix}", facecolor="white")
    plt.close(fig)


def subcaptions(fig: plt.Figure, axes_labels: list[tuple[plt.Axes, str]], y: float) -> None:
    for ax, text in axes_labels:
        box = ax.get_position()
        fig.text((box.x0 + box.x1) / 2, y, text, ha="center", va="top")


def robustness_figure() -> None:
    records = []
    for path in sorted(RESULTS.glob("mobility_aware_sensitivity_*.json")):
        payload = load(path)
        if "aggregate" not in payload or "rhc12" not in payload["aggregate"]:
            continue
        name = path.stem.replace("mobility_aware_sensitivity_", "")
        rhc_service = method_mean(payload, "rhc12", "total_service_rate")
        rhc_backlog = method_mean(payload, "rhc12", "hourly_unserved_kwh_total")
        records.append((
            sensitivity_family(name),
            100 * (dqn_mean(payload, "total_service_rate") - rhc_service),
            100 * (rhc_backlog - dqn_mean(payload, "hourly_unserved_kwh_total")) / rhc_backlog,
        ))

    families = ["Demand / capacity", "Vehicle", "Mobility"]
    style = {
        "Demand / capacity": (BLUE, "o", "////"),
        "Vehicle": (RED, "^", "\\\\\\\\"),
        "Mobility": (GREEN, "s", "xxxx"),
    }

    fig = plt.figure(figsize=(7.0, 2.55))
    grid = fig.add_gridspec(1, 3, left=0.07, right=0.99, bottom=0.27, top=0.97,
                            wspace=0.32, width_ratios=[1, 1, 0.9])
    ax_a = fig.add_subplot(grid[0, 0])
    ax_b = fig.add_subplot(grid[0, 1])
    c_grid = grid[0, 2].subgridspec(2, 1, hspace=0.12)
    ax_c1 = fig.add_subplot(c_grid[0, 0])
    ax_c2 = fig.add_subplot(c_grid[1, 0], sharex=ax_c1)

    rng = np.random.default_rng(17)
    for ax, col, ylabel in [
        (ax_a, 1, "Service difference from RHC (pp)"),
        (ax_b, 2, "Reduction in $B^{\\mathrm{cum}}$ from RHC (%)"),
    ]:
        groups = [[r[col] for r in records if r[0] == fam] for fam in families]
        box = ax.boxplot(groups, positions=[1, 2, 3], widths=0.5, patch_artist=True,
                         showfliers=False, medianprops={"color": BLACK, "linewidth": 1.2},
                         whiskerprops={"color": BLACK, "linewidth": 0.7, "linestyle": "--"},
                         capprops={"color": BLACK, "linewidth": 0.8})
        for patch, fam in zip(box["boxes"], families):
            color, _, hatch = style[fam]
            patch.set(facecolor="white", edgecolor=color, hatch=hatch, linewidth=0.9)
        for pos, values, fam in zip((1, 2, 3), groups, families):
            color, marker, _ = style[fam]
            jitter = rng.uniform(-0.12, 0.12, size=len(values))
            ax.scatter(pos + jitter, values, s=16, marker=marker, facecolor=color,
                       edgecolor=BLACK, linewidth=0.4, zorder=4)
        ax.axhline(0, color=BLACK, linewidth=0.8, linestyle="--", zorder=2)
        ax.set_xticks([1, 2, 3], ["Demand/\ncapacity", "Vehicle", "Mobility"])
        ax.set_xlim(0.45, 3.55)
        ax.grid(axis="x", visible=False)
        ax.set_ylabel(ylabel)
        ax.set_xlabel("Perturbed subsystem")

    offsets = (2, 4)
    service_gain, backlog_reduction = [], []
    for offset in offsets:
        payload = load(RESULTS / f"mobility_aware_spatial_holdout_rank_{offset}.json")
        service_gain.append(100 * (dqn_mean(payload, "total_service_rate")
                                   - method_mean(payload, "rhc12", "total_service_rate")))
        backlog_reduction.append((method_mean(payload, "rhc12", "hourly_unserved_kwh_total")
                                  - dqn_mean(payload, "hourly_unserved_kwh_total")) / 1000)
    x = np.arange(len(offsets))
    for ax, values, color, hatch, ylabel, fmt in [
        (ax_c1, service_gain, BLUE, "////", "Service gain\n(pp)", "{:.2f}"),
        (ax_c2, backlog_reduction, RED, "\\\\\\\\", "$B^{\\mathrm{cum}}$ reduction\n($10^3$ kWh h)", "{:.2f}"),
    ]:
        bars = ax.bar(x, values, width=0.5, facecolor="white", edgecolor=color,
                      hatch=hatch, linewidth=0.9, zorder=3)
        for bar, value in zip(bars, values):
            ax.text(bar.get_x() + bar.get_width() / 2, value * 1.03, fmt.format(value),
                    ha="center", va="bottom", fontsize=7)
        ax.set_ylim(0, 1.3 * max(values))
        ax.set_ylabel(ylabel, fontsize=7.5)
        ax.grid(axis="x", visible=False)
    ax_c1.tick_params(labelbottom=False)
    ax_c2.set_xticks(x, [f"Rank offset {o}" for o in offsets])
    ax_c2.set_xlim(-0.6, 1.6)
    ax_c2.set_xlabel("Held-out hotspot")
    subcaptions(fig, [(ax_a, "(a)"), (ax_b, "(b)"), (ax_c2, "(c)")], y=0.085)

    save(fig, "fig_robustness_scaling_ieee")


def tradeoff_figure() -> None:
    payload = load(RESULTS / "final_main_paired_comparison.json")
    agg = payload["aggregate"]
    seeds = np.array([(agg[f"dqn_seed_{s}"]["move_km"]["mean"],
                       agg[f"dqn_seed_{s}"]["hourly_unserved_kwh_total"]["mean"] / 1000)
                      for s in SEEDS])
    base = {m: (agg[m]["move_km"]["mean"], agg[m]["hourly_unserved_kwh_total"]["mean"] / 1000)
            for m in ("parked_storage", "rhc12", "milp12")}

    fig, ax = plt.subplots(figsize=(3.45, 2.6))
    px, py = base["parked_storage"]
    xs = np.linspace(0, 225, 50)
    for eff in (200, 250, 300):
        ax.plot(xs, py - eff * xs / 1000, color=GRID, linewidth=0.8, linestyle="-.", zorder=1)
        x_lab = min((py - 42) * 1000 / eff, 216)
        ax.text(x_lab, py - eff * x_lab / 1000, f"{eff}", fontsize=6.5, color="#404040",
                ha="center", va="center", zorder=3,
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.6})

    for sx, sy in seeds:
        ax.plot([px, sx], [py, sy], color=BLUE, linewidth=0.4, alpha=0.35, zorder=2)
    ax.scatter(seeds[:, 0], seeds[:, 1], s=26, marker="o", facecolor="white",
               edgecolor=BLUE, linewidth=1.0, zorder=5)
    mx, my = seeds.mean(axis=0)
    ax.scatter(mx, my, s=48, marker="D", facecolor=BLUE, edgecolor=BLACK, linewidth=0.6, zorder=6)

    marker_style = {
        "parked_storage": ("s", BLACK, "Parked storage"),
        "rhc12": ("^", GREEN, "12-h RHC"),
        "milp12": ("v", MAGENTA, "12-h MILP"),
    }
    for m, (marker, color, _) in marker_style.items():
        ax.scatter(*base[m], s=40, marker=marker, facecolor=color, edgecolor=BLACK,
                   linewidth=0.5, zorder=6)

    ax.set_xlim(-8, 225)
    ax.set_ylim(38, 96)
    ax.set_xlabel("Travel distance per 48-h episode (km)")
    ax.set_ylabel("$B^{\\mathrm{cum}}$ ($10^3$ kWh h)")
    handles = [
        Line2D([], [], linestyle="none", marker="o", markerfacecolor="white",
               markeredgecolor=BLUE, markersize=5, label="Graph Double DQN ($n=5$)"),
        Line2D([], [], linestyle="none", marker="D", markerfacecolor=BLUE,
               markeredgecolor=BLACK, markersize=5, label="Graph Double DQN mean"),
    ] + [
        Line2D([], [], linestyle="none", marker=mk, markerfacecolor=c, markeredgecolor=BLACK,
               markersize=5.5, label=lab) for mk, c, lab in marker_style.values()
    ] + [
        Line2D([], [], color=GRID, linestyle="-.", linewidth=0.8,
               label="Relief per km (kWh h km$^{-1}$)"),
    ]
    ax.legend(handles=handles, loc="upper right", borderpad=0.4, labelspacing=0.3,
              handletextpad=0.4)
    save(fig, "fig_service_mobility_tradeoff_ieee")


METHOD_STYLE = {
    "dqn": (BLUE, "o", "Graph Double DQN"),
    "rhc12": (GREEN, "^", "12-h RHC"),
    "milp12": (MAGENTA, "v", "12-h MILP"),
}


def sweep_points(family: str, setting: str, default: float) -> dict:
    main_payload = load(RESULTS / "final_main_paired_comparison.json")
    payloads = [(default, main_payload)] + [
        (float(p["settings"][setting]), p)
        for p in map(load, sorted(RESULTS.glob(f"mobility_aware_sensitivity_{family}_*.json")))
    ]
    payloads.sort(key=lambda item: item[0])
    out = {"x": np.array([x for x, _ in payloads])}
    for metric, scale in (("total_service_rate", 100.0), ("hourly_unserved_kwh_total", 1e-3)):
        seed_vals = np.array([[p["aggregate"][f"dqn_seed_{s}"][metric]["mean"] * scale for s in SEEDS]
                              for _, p in payloads])
        out[("dqn", metric)] = (seed_vals.mean(axis=1), seed_vals.std(axis=1, ddof=1))
        for method in ("rhc12", "milp12"):
            out[(method, metric)] = (np.array([p["aggregate"][method][metric]["mean"] * scale
                                               for _, p in payloads]), None)
    return out


def sensitivity_figure() -> None:
    sweeps = [
        ("travel", "travel_time_multiplier", 1.0, "Travel-time multiplier"),
        ("energy", "energy_capacity_kwh", 1000.0, "Vehicle energy (kWh)"),
        ("power", "mobile_power_kwh", 80.0, "Vehicle power (kW)"),
    ]
    metrics = [("total_service_rate", "Service ratio (%)"),
               ("hourly_unserved_kwh_total", "$B^{\\mathrm{cum}}$ ($10^3$ kWh h)")]
    fig, axes = plt.subplots(2, 3, figsize=(7.0, 3.2), sharex="col")
    fig.subplots_adjust(left=0.075, right=0.99, top=0.88, bottom=0.2, hspace=0.1, wspace=0.27)
    for col, (family, setting, default, xlabel) in enumerate(sweeps):
        data = sweep_points(family, setting, default)
        for row, (metric, ylabel) in enumerate(metrics):
            ax = axes[row, col]
            for method, (color, marker, label) in METHOD_STYLE.items():
                mean, std = data[(method, metric)]
                ax.plot(data["x"], mean, color=color, marker=marker, markersize=4.5,
                        markeredgecolor=BLACK, markeredgewidth=0.4, linewidth=1.0,
                        label=label, zorder=4 if method == "dqn" else 3)
                if std is not None:
                    ax.errorbar(data["x"], mean, yerr=std, fmt="none", ecolor=color,
                                elinewidth=0.8, capsize=2.2, capthick=0.8, zorder=4)
            ax.axvline(default, color=BLACK, linewidth=0.7, linestyle=":", zorder=1)
            if col == 0:
                ax.set_ylabel(ylabel)
            if family == "travel":
                ax.set_xscale("log", base=2)
                ax.set_xticks(data["x"], [f"{v:g}" for v in data["x"]])
                ax.minorticks_off()
            else:
                ax.set_xticks(data["x"])
        axes[1, col].set_xlabel(xlabel)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    handles.append(Line2D([], [], color=BLACK, linewidth=0.7, linestyle=":"))
    labels.append("Main setting")
    fig.legend(handles, labels, loc="upper center", ncol=4, bbox_to_anchor=(0.53, 1.0),
               columnspacing=1.4, handletextpad=0.5)
    subcaptions(fig, [(axes[1, 0], "(a)"), (axes[1, 1], "(b)"), (axes[1, 2], "(c)")], y=0.065)
    save(fig, "fig_parameter_sensitivity_ieee")


def training_figure() -> None:
    seed_style = [(BLUE, "o"), (RED, "^"), (GREEN, "s"), (MAGENTA, "D"), (BLACK, "v")]
    fig, axes = plt.subplots(2, 1, figsize=(3.45, 3.6), sharex=True)
    fig.subplots_adjust(hspace=0.08)
    for seed, (color, marker) in zip(SEEDS, seed_style):
        log = load(RESULTS / "training" / f"real12_dispatch_quota_mobility_aware_200_seed{seed}.json")
        history = log["validation_history"]
        epochs = np.array([row["epoch"] for row in history])
        best = log["best_validation_epoch"]
        for ax, metric, scale in ((axes[0], "total_service_rate", 100.0),
                                  (axes[1], "hourly_unserved_kwh_total", 1e-3)):
            values = np.array([row[metric] for row in history]) * scale
            ax.plot(epochs, values, color=color, marker=marker, markersize=3.2, markevery=4,
                    markeredgecolor=BLACK, markeredgewidth=0.3, linewidth=0.9, label=f"Seed {seed}")
            ax.scatter(best, values[epochs == best], marker="*", s=70, facecolor=color,
                       edgecolor=BLACK, linewidth=0.5, zorder=5)
    axes[0].set_ylabel("Validation service ratio (%)")
    axes[1].set_ylabel("Validation $B^{\\mathrm{cum}}$ ($10^3$ kWh h)")
    axes[1].set_xlabel("Training iteration")
    axes[1].set_xlim(-3, 200)
    handles, labels = axes[0].get_legend_handles_labels()
    handles.append(Line2D([], [], linestyle="none", marker="*", markersize=7,
                          markerfacecolor="white", markeredgecolor=BLACK))
    labels.append("Selected checkpoint")
    axes[1].legend(handles, labels, loc="upper right", ncol=2, columnspacing=0.8,
                   handletextpad=0.3, labelspacing=0.25, fontsize=6.5)
    save(fig, "fig_training_curves_ieee")


TRACE_RESULTS = RESULTS / "trace_main_comparison.json"
TRACE_HOURLY = RESULTS / "trace_main_hourly.json"
PROFILE_STYLE = {
    "parked_storage": (BLACK, "-.", "Parked storage"),
    "rhc12": (GREEN, "-", "12-h RHC"),
    "milp12": (MAGENTA, "--", "12-h MILP"),
    "dqn": (BLUE, "-", "Graph Double DQN"),
}


def representative_case(results: dict) -> tuple[str, str]:
    """Median test window by DDQN-vs-RHC B^cum reduction; seed closest to the seed mean there."""
    metric = "hourly_unserved_kwh_total"
    raw = results["raw_results"]
    seeds = [f"dqn_seed_{s}" for s in SEEDS]
    windows = [ep["scenario_id"] for ep in results["manifest"]["episodes"]]
    by = {label: {row["scenario_id"]: row[metric] for row in raw[label]} for label in seeds + ["rhc12"]}
    gain = {w: by["rhc12"][w] - np.mean([by[s][w] for s in seeds]) for w in windows}
    window = sorted(windows, key=gain.get)[len(windows) // 2]
    seed_mean = np.mean([by[s][window] for s in seeds])
    seed = min(seeds, key=lambda s: abs(by[s][window] - seed_mean))
    return window, seed


def backlog_profile_figure(window: str, seed: str) -> None:
    hourly = load(TRACE_HOURLY)
    settings = load(TRACE_RESULTS)["settings"]
    reserve = float(settings["soc_reserve_kwh"])
    initial_energy = settings["fleet"] * (
        settings["energy_capacity_kwh"] * (settings.get("initial_soc_fraction") or 1.0) - reserve) / 1000
    traces = hourly["traces"]
    steps = {m: traces[seed if m == "dqn" else m][window]["steps"] for m in PROFILE_STYLE}
    # Values recorded after interval t describe the state at time t + 1.
    hours = np.arange(len(steps["dqn"]) + 1)

    fig, (ax_q, ax_e) = plt.subplots(2, 1, figsize=(3.45, 3.5), sharex=True)
    fig.subplots_adjust(hspace=0.08, top=0.885, bottom=0.12, left=0.16, right=0.97)
    for method, (color, style, label) in PROFILE_STYLE.items():
        width = 1.5 if method == "dqn" else 1.0
        backlog = [0.0] + [sum(s["queue_kwh"]) / 1000 for s in steps[method]]
        energy = [initial_energy] + [
            np.clip(np.array(s["vehicle_soc_kwh"]) - reserve, 0, None).sum() / 1000
            for s in steps[method]]
        ax_q.plot(hours, backlog, color=color, linestyle=style, linewidth=width, label=label,
                  zorder=4 if method == "dqn" else 3)
        ax_e.plot(hours, energy, color=color, linestyle=style, linewidth=width,
                  zorder=4 if method == "dqn" else 3)
    for ax in (ax_q, ax_e):
        ax.axvline(24, color=BLACK, linewidth=0.6, linestyle=":")
    ax_q.text(12, 0.97, "27 Feb", transform=ax_q.get_xaxis_transform(), ha="center", va="top", fontsize=7)
    ax_q.text(36, 0.97, "28 Feb", transform=ax_q.get_xaxis_transform(), ha="center", va="top", fontsize=7)
    ax_q.set_ylabel("Network backlog\n($10^3$ kWh)")
    ax_e.set_ylabel("Fleet energy above\nreserve ($10^3$ kWh)")
    ax_e.set_ylim(0, 6.6)
    ax_e.set_xlim(0, hours[-1])
    ax_e.set_xticks(range(0, hours[-1] + 1, 6))
    ax_e.set_xlabel("Time (h)")
    fig.legend(*ax_q.get_legend_handles_labels(), loc="upper center", ncol=2,
               bbox_to_anchor=(0.56, 1.0), columnspacing=1.0, handlelength=2.2, handletextpad=0.4,
               labelspacing=0.25)
    for ax, text in ((ax_q, "(a)"), (ax_e, "(b)")):
        ax.text(0.015, 0.95, text, transform=ax.transAxes, ha="left", va="top",
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 1})
    save(fig, "fig_backlog_profile_ieee")


def fleet_schedule_figure(window: str, seed: str) -> None:
    from matplotlib.patches import Patch
    hourly = load(TRACE_HOURLY)
    steps = hourly["traces"][seed][window]["steps"]
    n_taz = len(hourly["taz_ids"])
    service = np.array([s["vehicle_service_kwh"] for s in steps])
    position = np.array([s["vehicle_position"] for s in steps]) + 1
    moving = np.array([s["vehicle_travel_remaining_h"] for s in steps]) > 0
    hours = np.arange(len(steps))
    fleet = service.shape[1]

    fig, axes = plt.subplots(fleet, 1, figsize=(3.45, 5.4), sharex=True)
    fig.subplots_adjust(hspace=0.0, top=0.93, bottom=0.08, left=0.15, right=0.86)
    for k, ax in enumerate(axes):
        for h in hours[moving[:, k]]:
            ax.axvspan(h, h + 1, color="#D0D0D0", linewidth=0, zorder=0)
        ax.bar(hours + 0.5, service[:, k], width=0.8, facecolor="white", edgecolor=BLUE,
               hatch="\\\\\\\\", linewidth=0.6, zorder=2)
        ax.set_ylim(0, 125)
        ax.set_yticks([0, 40, 80])
        ax.grid(axis="x", visible=False)
        ax.text(0.012, 0.95, f"Vehicle #{k + 1}", transform=ax.transAxes, ha="left", va="top",
                fontsize=7, bbox={"facecolor": "white", "edgecolor": BLACK, "linewidth": 0.5, "pad": 1.2})
        loc = ax.twinx()
        parked = np.where(moving[:, k], np.nan, position[:, k])
        loc.plot(hours + 0.5, position[:, k], color=BLACK, linestyle="--", linewidth=0.6, zorder=3)
        loc.plot(hours + 0.5, parked, linestyle="none", marker="*", markersize=4.2,
                 markerfacecolor="white", markeredgecolor=BLACK, markeredgewidth=0.5, zorder=4)
        loc.set_ylim(0, n_taz * 1.3)
        loc.set_yticks([1, 4, 7, 10, 12])
        loc.tick_params(axis="y", direction="in", labelsize=6.5)
        loc.grid(False)
    fig.text(0.03, 0.5, "Mobile service energy (kWh)", rotation=90, ha="center", va="center")
    fig.text(0.965, 0.5, "TAZ location", rotation=90, ha="center", va="center")
    axes[-1].set_xlim(0, len(hours))
    axes[-1].set_xticks(range(0, len(hours) + 1, 6))
    axes[-1].set_xlabel("Time (h)")
    fig.legend(handles=[
        Patch(facecolor="white", edgecolor=BLUE, hatch="\\\\\\\\", label="Service"),
        Line2D([], [], color=BLACK, linestyle="--", linewidth=0.6, marker="*", markersize=5,
               markerfacecolor="white", label="Location"),
        Patch(facecolor="#D0D0D0", label="In transit"),
    ], loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.0), handlelength=1.8, columnspacing=1.2)
    save(fig, "fig_fleet_schedule_ieee")


def main() -> None:
    apply_style()
    robustness_figure()
    tradeoff_figure()
    sensitivity_figure()
    training_figure()
    if TRACE_RESULTS.exists() and TRACE_HOURLY.exists():
        window, seed = representative_case(load(TRACE_RESULTS))
        print(f"trace figures: window={window}, policy={seed}")
        backlog_profile_figure(window, seed)
        fleet_schedule_figure(window, seed)


if __name__ == "__main__":
    main()
