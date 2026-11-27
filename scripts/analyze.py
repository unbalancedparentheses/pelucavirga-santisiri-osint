#!/usr/bin/env python3
"""
Reproducible OSINT analysis of public X (Twitter) API v2 snapshots
comparing @PelucaVirga (id=1794389425549352960) and @santisiri (id=9321342).

Zero external dependencies (Python 3 standard library only).
Run from repository root:
    python3 scripts/analyze.py
"""

from collections import Counter
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import random
import re

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
ART = timezone(timedelta(hours=-3))

# Twitter Snowflake epoch (2010-11-04T01:42:54.657Z)
TWITTER_EPOCH_MS = 1288834974657

# Referenced deleted @PelucaVirga reply in @DiPace4/@santisiri thread (Oct 28, 2026)
# Preserved via @notengo19866's surviving reply (id=2115531999436050790).
DELETED_OCT28_PV_ID = 2115517168108634439
OCT28_SS_REPLY_ID = 2115516967214084526
OCT28_SS_RT_ID = 2115516921471021230


def decode_snowflake(tweet_id: int) -> datetime:
    ms = (int(tweet_id) >> 22) + TWITTER_EPOCH_MS
    return datetime.fromtimestamp(ms / 1000.0, tz=timezone.utc)


def load_json(name: str):
    with open(DATA / name, "r", encoding="utf-8") as f:
        return json.load(f)


def nearest_gap_seconds(ts: float, sorted_ss_ts: list[float]) -> float:
    return min(abs(s - ts) for s in sorted_ss_ts)


def main() -> None:
    profiles = load_json("profiles.json")
    pv = load_json("pelucavirga_timeline.json")
    ss = load_json("santisiri_timeline.json")
    ss_extra = load_json("santisiri_extra_dates.json")
    ss_oct28 = load_json("santisiri_oct28.json")
    pv_following = load_json("pv_following.json")
    pv_followers = load_json("pv_followers.json")
    prior_replies = load_json("pv_prior_history_replies.json")

    # Merge deduplicated @santisiri tweets across all windows
    ss_map = {}
    for t in ss["tweets"]:
        ss_map[t["id"]] = t
    for batch in ss_extra:
        for t in batch.get("data", []):
            ss_map[t["id"]] = t
    for t in ss_oct28.get("data", []):
        ss_map[t["id"]] = t

    ss_all = sorted(ss_map.values(), key=lambda x: x["created_at"])
    pv_all = sorted(pv["tweets"], key=lambda x: x["created_at"])

    print("=" * 72)
    print("1. ACCOUNT PROFILES & DATASET COVERAGE")
    print("=" * 72)
    for u in profiles.get("data", []):
        m = u["public_metrics"]
        print(
            f"@{u['username']} (id={u['id']}, created={u['created_at']}) | "
            f"tweets={m['tweet_count']} followers={m['followers_count']} following={m['following_count']}"
        )
    print(f"Loaded @PelucaVirga tweets: {len(pv_all)} (all surviving tweets)")
    print(f"Loaded @santisiri tweets:   {len(ss_all)} (Nov 3-27 + overlapping dates)")
    print(
        f"Replies to user ID 1794389425549352960 (May 2024 - Sep 2026): "
        f"{prior_replies.get('meta', {}).get('result_count', 0)}"
    )

    print("\n" + "=" * 72)
    print("2. OCT 28, 2026 SNOWFLAKE TIMESTAMP DECODING (DELETED REPLY)")
    print("=" * 72)
    dt_rt = decode_snowflake(OCT28_SS_RT_ID)
    dt_ss = decode_snowflake(OCT28_SS_REPLY_ID)
    dt_pv_del = decode_snowflake(DELETED_OCT28_PV_ID)
    print(f"@santisiri RT    ({OCT28_SS_RT_ID}): ART {dt_rt.astimezone(ART).isoformat()}")
    print(f"@santisiri reply ({OCT28_SS_REPLY_ID}): ART {dt_ss.astimezone(ART).isoformat()}")
    print(f"@PelucaVirga del ({DELETED_OCT28_PV_ID}): ART {dt_pv_del.astimezone(ART).isoformat()}")
    print(f"Gap (@santisiri reply -> deleted @PelucaVirga reply): {(dt_pv_del - dt_ss).total_seconds():.3f} s")

    print("\n" + "=" * 72)
    print("3. POSTING HOURS DISTRIBUTION (ART = UTC-3, EXCLUDING PURE RTs)")
    print("=" * 72)

    def non_rt(tweets):
        return [
            t
            for t in tweets
            if not any(r["type"] == "retweeted" for r in t.get("referenced_tweets", []))
        ]

    pv_orig = non_rt(pv_all)
    ss_orig = non_rt(ss_all)
    pv_hours = Counter(
        datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")).astimezone(ART).hour
        for t in pv_orig
    )
    ss_hours_counter = Counter(
        datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")).astimezone(ART).hour
        for t in ss_orig
    )
    blocks = [
        ("00:00-00:59", [0]),
        ("01:00-05:59 (Sleep)", [1, 2, 3, 4, 5]),
        ("06:00-09:59 (Morning)", [6, 7, 8, 9]),
        ("10:00-14:59 (Midday)", [10, 11, 12, 13, 14]),
        ("15:00-19:59 (Afternoon)", [15, 16, 17, 18, 19]),
        ("20:00-23:59 (Evening)", [20, 21, 22, 23]),
    ]
    print(f"{'Block (ART)':<24} | {'@PelucaVirga':>15} | {'@santisiri':>15}")
    print("-" * 60)
    for label, hrs in blocks:
        pn = sum(pv_hours[h] for h in hrs)
        sn = sum(ss_hours_counter[h] for h in hrs)
        print(
            f"{label:<24} | {pn:3d} ({pn/len(pv_orig)*100:5.1f}%) | "
            f"{sn:4d} ({sn/len(ss_orig)*100:5.1f}%)"
        )

    print("\n" + "=" * 72)
    print("4. CLOSEST TIMESTAMP PAIRS (WITHIN 5 MINUTES, ART)")
    print("=" * 72)
    pv_entries = [
        (
            datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")),
            t["id"],
            (t.get("note_tweet", {}).get("text") or t["text"]).replace("\n", " "),
        )
        for t in pv_all
    ]
    pv_entries.append((dt_pv_del, str(DELETED_OCT28_PV_ID), "[DELETED reply in @DiPace4/@santisiri thread]"))
    pv_entries.sort(key=lambda x: x[0])

    pairs = []
    for pdt, pid, ptxt in pv_entries:
        for st in ss_all:
            sdt = datetime.fromisoformat(st["created_at"].replace("Z", "+00:00"))
            diff = (sdt - pdt).total_seconds()
            if abs(diff) <= 300:
                stxt = (st.get("note_tweet", {}).get("text") or st["text"]).replace("\n", " ")
                pairs.append((abs(diff), diff, pdt.astimezone(ART), sdt.astimezone(ART), pid, st["id"], ptxt, stxt))
    pairs.sort(key=lambda x: x[0])
    for abs_s, s, pdt, sdt, pid, sid, ptxt, stxt in pairs:
        sign = "+" if s >= 0 else "-"
        print(f"  gap={sign}{abs(s)/60:5.2f}m ({int(abs_s):3d}s) | PV {pdt.strftime('%Y-%m-%d %H:%M:%S')} vs SS {sdt.strftime('%H:%M:%S')}")
        print(f"    PV({pid}): {ptxt[:100]}")
        print(f"    SS({sid}): {stxt[:100]}")

    print("\n" + "=" * 72)
    print("5. MONTE CARLO PERMUTATION TEST (N = 10,000, SEED = 42)")
    print("=" * 72)
    ss_ts = [datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")).timestamp() for t in ss_all]
    ss_empirical_hours = [
        datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")).astimezone(ART).hour
        for t in ss_all
    ]

    for label, dts in [
        ("21 surviving tweets only (unbiased primary)", [x[0] for x in pv_entries if x[1] != str(DELETED_OCT28_PV_ID)]),
        ("All 22 timestamps (sensitivity check; incl. Oct 28 deleted)", [x[0] for x in pv_entries]),
    ]:
        obs_gaps = [nearest_gap_seconds(dt.timestamp(), ss_ts) for dt in dts]
        obs_w2 = sum(1 for g in obs_gaps if g <= 120)
        obs_w4 = sum(1 for g in obs_gaps if g <= 240)
        obs_w5 = sum(1 for g in obs_gaps if g <= 300)
        med = sorted(obs_gaps)[len(obs_gaps) // 2]

        rng = random.Random(42)
        n_trials = 10_000
        dates = [dt.astimezone(ART).date() for dt in dts]
        c2 = c4 = c5 = c_med = 0
        e2 = e4 = e5 = e_med = 0.0
        for _ in range(n_trials):
            gs = []
            for d in dates:
                h = rng.choice(ss_empirical_hours)
                dt_sim = datetime(d.year, d.month, d.day, h, 0, 0, tzinfo=ART) + timedelta(
                    seconds=rng.random() * 3600.0
                )
                gs.append(nearest_gap_seconds(dt_sim.timestamp(), ss_ts))
            k2 = sum(1 for g in gs if g <= 120)
            k4 = sum(1 for g in gs if g <= 240)
            k5 = sum(1 for g in gs if g <= 300)
            m_sim = sorted(gs)[len(gs) // 2]
            e2 += k2
            e4 += k4
            e5 += k5
            e_med += m_sim
            if k2 >= obs_w2:
                c2 += 1
            if k4 >= obs_w4:
                c4 += 1
            if k5 >= obs_w5:
                c5 += 1
            if m_sim <= med:
                c_med += 1

        print(f"\n[{label}] median={med/60:.2f}m, min={min(obs_gaps):.1f}s")
        print(f"  median gap (threshold-free): expected={e_med/n_trials/60:.2f}m, observed={med/60:.2f}m, p={c_med/n_trials:.4f}")
        print(f"  <=2 min: expected={e2/n_trials:.2f}, observed={obs_w2}, p={c2/n_trials:.4f}")
        print(f"  <=4 min: expected={e4/n_trials:.2f}, observed={obs_w4}, p={c4/n_trials:.4f}")
        print(f"  <=5 min: expected={e5/n_trials:.2f}, observed={obs_w5}, p={c5/n_trials:.4f}")

    print("\n" + "=" * 72)
    print("6. @PelucaVirga FOLLOW GRAPH")
    print("=" * 72)
    print("Following (3):", [f"@{u['username']}" for u in pv_following.get("data", [])])
    fols = pv_followers.get("data", [])
    print(f"Followers ({len(fols)}, reverse-chronological; bottom = oldest):")
    for idx, u in enumerate(fols, 1):
        print(f"  #{idx:02d} @{u['username']:<18} (followers={u['public_metrics']['followers_count']:>6}) | {u['name']}")


if __name__ == "__main__":
    main()
