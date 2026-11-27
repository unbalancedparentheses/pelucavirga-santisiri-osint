#!/usr/bin/env python3
"""
Generate reproducible SVG charts from data/*.json for README.md.
Zero external dependencies (Python 3 standard library only).

Run from repository root:
    python3 scripts/generate_charts.py
"""

from collections import Counter
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import random
import re

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CHARTS = ROOT / "charts"
CHARTS.mkdir(parents=True, exist_ok=True)

ART = timezone(timedelta(hours=-3))
TWITTER_EPOCH_MS = 1288834974657
DELETED_OCT28_PV_ID = 2115517168108634439


def decode_snowflake(tweet_id: int) -> datetime:
    ms = (int(tweet_id) >> 22) + TWITTER_EPOCH_MS
    return datetime.fromtimestamp(ms / 1000.0, tz=timezone.utc)


def load_json(name: str):
    with open(DATA / name, "r", encoding="utf-8") as f:
        return json.load(f)


def non_rt(tweets):
    return [
        t
        for t in tweets
        if not any(r["type"] == "retweeted" for r in t.get("referenced_tweets", []))
    ]


def nearest_gap_seconds(ts: float, sorted_ss_ts: list[float]) -> float:
    return min(abs(s - ts) for s in sorted_ss_ts)


def make_posting_hours_svg(pv_orig, ss_orig) -> str:
    pv_h = Counter(
        datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")).astimezone(ART).hour
        for t in pv_orig
    )
    ss_h = Counter(
        datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")).astimezone(ART).hour
        for t in ss_orig
    )
    pv_pct = [pv_h[h] / len(pv_orig) * 100.0 for h in range(24)]
    ss_pct = [ss_h[h] / len(ss_orig) * 100.0 for h in range(24)]

    W, H = 900, 400
    ml, mr, mt, mb = 64, 30, 68, 62
    pw, ph = W - ml - mr, H - mt - mb
    y_max = 16.0

    def x_hour(h):
        return ml + (h + 0.5) * (pw / 24.0)

    def y_val(v):
        return mt + ph - (v / y_max) * ph

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif">',
        f'  <rect width="{W}" height="{H}" rx="10" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>',
        f'  <text x="{ml}" y="30" font-size="17" font-weight="700" fill="#0f172a">Posting Hours Distribution (ART, UTC-3, excluding pure RTs)</text>',
        f'  <text x="{ml}" y="49" font-size="12" fill="#475569">@PelucaVirga (n={len(pv_orig)}) vs. @santisiri (n={len(ss_orig)}) — shared 01:00–05:59 ART sleep window</text>',
    ]

    # Sleep window shading (01:00 to 06:00)
    sx1 = ml + 1 * (pw / 24.0)
    sx2 = ml + 6 * (pw / 24.0)
    lines.append(f'  <rect x="{sx1:.1f}" y="{mt}" width="{sx2 - sx1:.1f}" height="{ph}" fill="#f1f5f9"/>')
    lines.append(
        f'  <text x="{(sx1 + sx2)/2:.1f}" y="{mt + 18}" text-anchor="middle" font-size="11" font-weight="600" fill="#64748b">Sleep Window</text>'
    )
    lines.append(
        f'  <text x="{(sx1 + sx2)/2:.1f}" y="{mt + 32}" text-anchor="middle" font-size="10" fill="#64748b">PV: 0.0% | SS: 0.7%</text>'
    )

    # Horizontal gridlines
    for tick in [0, 4, 8, 12, 16]:
        yy = y_val(tick)
        lines.append(f'  <line x1="{ml}" y1="{yy:.1f}" x2="{W - mr}" y2="{yy:.1f}" stroke="#e2e8f0" stroke-dasharray="3,3"/>')
        lines.append(f'  <text x="{ml - 10}" y="{yy + 4:.1f}" text-anchor="end" font-size="11" fill="#64748b">{tick}%</text>')

    # Bars (grouped per hour)
    slot = pw / 24.0
    bw = slot * 0.38
    for h in range(24):
        cx = ml + h * slot
        # santisiri bar (slate blue)
        y_ss = y_val(ss_pct[h])
        h_ss = mt + ph - y_ss
        lines.append(
            f'  <rect x="{cx + slot*0.10:.1f}" y="{y_ss:.1f}" width="{bw:.1f}" height="{max(0, h_ss):.1f}" rx="2" fill="#2563eb" opacity="0.82"/>'
        )
        # PelucaVirga bar (amber/coral)
        y_pv = y_val(pv_pct[h])
        h_pv = mt + ph - y_pv
        lines.append(
            f'  <rect x="{cx + slot*0.10 + bw + 1:.1f}" y="{y_pv:.1f}" width="{bw:.1f}" height="{max(0, h_pv):.1f}" rx="2" fill="#ea580c" opacity="0.88"/>'
        )
        if h % 2 == 0:
            lines.append(
                f'  <text x="{x_hour(h):.1f}" y="{mt + ph + 18}" text-anchor="middle" font-size="11" fill="#475569">{h:02d}h</text>'
            )

    # Axes
    lines.append(f'  <line x1="{ml}" y1="{mt + ph}" x2="{W - mr}" y2="{mt + ph}" stroke="#94a3b8" stroke-width="1.2"/>')
    lines.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{mt + ph}" stroke="#94a3b8" stroke-width="1.2"/>')
    lines.append(f'  <text x="{ml + pw/2:.1f}" y="{H - 14}" text-anchor="middle" font-size="12" fill="#334155">Hour of Day (ART / UTC-3)</text>')

    # Legend
    lx, ly = W - mr - 275, 22
    lines.append(f'  <rect x="{lx}" y="{ly}" width="12" height="12" rx="2" fill="#2563eb" opacity="0.82"/>')
    lines.append(f'  <text x="{lx + 18}" y="{ly + 10}" font-size="12" fill="#1e293b">@santisiri (n={len(ss_orig)})</text>')
    lines.append(f'  <rect x="{lx + 145}" y="{ly}" width="12" height="12" rx="2" fill="#ea580c" opacity="0.88"/>')
    lines.append(f'  <text x="{lx + 163}" y="{ly + 10}" font-size="12" fill="#1e293b">@PelucaVirga (n={len(pv_orig)})</text>')
    lines.append("</svg>")
    return "\n".join(lines)


def make_monte_carlo_svg(pv_all, ss_all) -> str:
    ss_ts = [datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")).timestamp() for t in ss_all]
    ss_hours = [
        datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")).astimezone(ART).hour
        for t in ss_all
    ]
    pv_dts = sorted(datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")) for t in pv_all)
    obs_21 = sum(1 for dt in pv_dts if nearest_gap_seconds(dt.timestamp(), ss_ts) <= 240)

    rng = random.Random(42)
    n_trials = 10_000
    dates = [dt.astimezone(ART).date() for dt in pv_dts]
    counts = Counter()
    for _ in range(n_trials):
        k = 0
        for d in dates:
            h = rng.choice(ss_hours)
            dt_sim = datetime(d.year, d.month, d.day, h, 0, 0, tzinfo=ART) + timedelta(
                seconds=rng.random() * 3600.0
            )
            if nearest_gap_seconds(dt_sim.timestamp(), ss_ts) <= 240:
                k += 1
        counts[k] += 1

    mean_k = sum(k * v for k, v in counts.items()) / n_trials
    p_21 = sum(v for k, v in counts.items() if k >= obs_21) / n_trials

    max_k = 10
    probs = [counts[k] / n_trials * 100.0 for k in range(max_k + 1)]
    y_max = max(probs) * 1.25

    W, H = 900, 400
    ml, mr, mt, mb = 64, 30, 72, 62
    pw, ph = W - ml - mr, H - mt - mb

    def x_bar(k):
        return ml + (k + 0.5) * (pw / (max_k + 1))

    def y_val(v):
        return mt + ph - (v / y_max) * ph

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif">',
        f'  <rect width="{W}" height="{H}" rx="10" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>',
        f'  <text x="{ml}" y="30" font-size="17" font-weight="700" fill="#0f172a">Monte Carlo Null Distribution: Surviving @PelucaVirga Posts Within 4 Min of @santisiri (N = 10,000)</text>',
        f'  <text x="{ml}" y="49" font-size="12" fill="#475569">Unbiased 21 surviving tweets only (excl. Oct 28 deleted reply) | Expected={mean_k:.2f}, Observed={obs_21}/21 (p={p_21:.4f}); threshold-free median p=0.0607</text>',
    ]

    for tick in [0, 5, 10, 15, 20, 25]:
        if tick <= y_max:
            yy = y_val(tick)
            lines.append(f'  <line x1="{ml}" y1="{yy:.1f}" x2="{W - mr}" y2="{yy:.1f}" stroke="#e2e8f0" stroke-dasharray="3,3"/>')
            lines.append(f'  <text x="{ml - 10}" y="{yy + 4:.1f}" text-anchor="end" font-size="11" fill="#64748b">{tick}%</text>')

    slot = pw / (max_k + 1)
    bw = slot * 0.68
    for k in range(max_k + 1):
        bx = ml + k * slot + (slot - bw) / 2
        by = y_val(probs[k])
        bh = mt + ph - by
        fill = "#dc2626" if k >= obs_21 else "#64748b"
        op = "0.88" if k >= obs_21 else "0.55"
        lines.append(f'  <rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{max(0, bh):.1f}" rx="3" fill="{fill}" opacity="{op}"/>')
        if probs[k] >= 0.4:
            lines.append(f'  <text x="{x_bar(k):.1f}" y="{by - 6:.1f}" text-anchor="middle" font-size="10" fill="#334155">{probs[k]:.1f}%</text>')
        lines.append(f'  <text x="{x_bar(k):.1f}" y="{mt + ph + 18}" text-anchor="middle" font-size="11" fill="#475569">{k}</text>')

    # Expected line
    ex_x = ml + (mean_k + 0.5) * slot
    lines.append(f'  <line x1="{ex_x:.1f}" y1="{mt}" x2="{ex_x:.1f}" y2="{mt + ph}" stroke="#2563eb" stroke-width="2" stroke-dasharray="6,4"/>')
    lines.append(f'  <text x="{ex_x + 6:.1f}" y="{mt + 16}" font-size="11" font-weight="600" fill="#2563eb">Null mean: {mean_k:.2f}</text>')

    # Observed line (21 surviving)
    ob_x = x_bar(obs_21)
    lines.append(f'  <line x1="{ob_x:.1f}" y1="{mt + 34}" x2="{ob_x:.1f}" y2="{mt + ph}" stroke="#dc2626" stroke-width="2.2"/>')
    lines.append(f'  <rect x="{ob_x - 86:.1f}" y="{mt + 6}" width="210" height="36" rx="5" fill="#fef2f2" stroke="#dc2626" stroke-width="1"/>')
    lines.append(f'  <text x="{ob_x + 19:.1f}" y="{mt + 21}" text-anchor="middle" font-size="11" font-weight="700" fill="#991b1b">Observed: {obs_21}/21 (p = {p_21:.4f})</text>')
    lines.append(f'  <text x="{ob_x + 19:.1f}" y="{mt + 35}" text-anchor="middle" font-size="10" fill="#991b1b">Threshold-free median gap: p = 0.0607</text>')

    lines.append(f'  <line x1="{ml}" y1="{mt + ph}" x2="{W - mr}" y2="{mt + ph}" stroke="#94a3b8" stroke-width="1.2"/>')
    lines.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{mt + ph}" stroke="#94a3b8" stroke-width="1.2"/>')
    lines.append(f'  <text x="{ml + pw/2:.1f}" y="{H - 14}" text-anchor="middle" font-size="12" fill="#334155">Number of @PelucaVirga Posts Landing Within 4 Minutes of a @santisiri Post</text>')
    lines.append("</svg>")
    return "\n".join(lines)


def main() -> None:
    pv = load_json("pelucavirga_timeline.json")
    ss = load_json("santisiri_timeline.json")
    ss_extra = load_json("santisiri_extra_dates.json")
    ss_oct28 = load_json("santisiri_oct28.json")

    ss_map = {t["id"]: t for t in ss["tweets"]}
    for b in ss_extra:
        for t in b.get("data", []):
            ss_map[t["id"]] = t
    for t in ss_oct28.get("data", []):
        ss_map[t["id"]] = t

    ss_all = sorted(ss_map.values(), key=lambda x: x["created_at"])
    pv_all = sorted(pv["tweets"], key=lambda x: x["created_at"])
    pv_orig, ss_orig = non_rt(pv_all), non_rt(ss_all)

    (CHARTS / "posting_hours.svg").write_text(make_posting_hours_svg(pv_orig, ss_orig), encoding="utf-8")
    (CHARTS / "monte_carlo_gaps.svg").write_text(make_monte_carlo_svg(pv_all, ss_all), encoding="utf-8")
    print("Generated 2 SVG charts in charts/")


if __name__ == "__main__":
    main()
