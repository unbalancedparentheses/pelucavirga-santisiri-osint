#!/usr/bin/env python3
"""
Data-collection script for reproducing the X API v2 snapshots in data/.

Requires an X API v2 Bearer Token with pay-per-use / full-archive access:
    export X_BEARER_TOKEN="your_token_here"
    python3 scripts/fetch.py
"""

from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import time
import urllib.error
import urllib.parse
import urllib.request

DATA = Path(__file__).resolve().parent.parent / "data"
DATA.mkdir(parents=True, exist_ok=True)


def get_json(url: str, headers: dict[str, str]) -> dict:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def save_json(name: str, obj: object) -> None:
    with open(DATA / name, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)


def fetch_timeline(uid: str, headers: dict[str, str], max_pages: int = 5, start_time: str | None = None) -> dict:
    all_tweets, inc_users, inc_tweets = [], {}, {}
    next_token = None
    for _ in range(max_pages):
        params = {
            "max_results": "100",
            "tweet.fields": "created_at,author_id,conversation_id,in_reply_to_user_id,referenced_tweets,public_metrics,note_tweet,entities,lang",
            "expansions": "in_reply_to_user_id,referenced_tweets.id,referenced_tweets.id.author_id",
            "user.fields": "username,name",
        }
        if start_time:
            params["start_time"] = start_time
        if next_token:
            params["pagination_token"] = next_token
        res = get_json(f"https://api.x.com/2/users/{uid}/tweets?" + urllib.parse.urlencode(params), headers)
        for u in res.get("includes", {}).get("users", []):
            inc_users[u["id"]] = u
        for rt in res.get("includes", {}).get("tweets", []):
            inc_tweets[rt["id"]] = rt
        batch = res.get("data", [])
        all_tweets.extend(batch)
        next_token = res.get("meta", {}).get("next_token")
        if not next_token or not batch:
            break
        time.sleep(0.6)
    return {"tweets": all_tweets, "users": inc_users, "ref_tweets": inc_tweets, "has_more": bool(next_token)}


def main() -> None:
    token = os.environ.get("X_BEARER_TOKEN")
    if not token:
        raise SystemExit("Set X_BEARER_TOKEN in your environment before running fetch.py")
    headers = {"Authorization": f"Bearer {token}"}

    profiles = get_json(
        "https://api.x.com/2/users/by?usernames=PelucaVirga,santisiri"
        "&user.fields=created_at,description,location,public_metrics,verified,protected,entities",
        headers,
    )
    save_json("profiles.json", profiles)
    by_name = {u["username"].lower(): u for u in profiles["data"]}
    pv_id = by_name["pelucavirga"]["id"]
    ss_id = by_name["santisiri"]["id"]

    pv = fetch_timeline(pv_id, headers, max_pages=4)
    save_json("pelucavirga_timeline.json", pv)
    pv_oldest = min(t["created_at"] for t in pv["tweets"])

    ss = fetch_timeline(ss_id, headers, max_pages=5, start_time=pv_oldest)
    save_json("santisiri_timeline.json", ss)

    save_json(
        "pv_following.json",
        get_json(
            f"https://api.x.com/2/users/{pv_id}/following?max_results=100"
            "&user.fields=username,name,description,public_metrics,created_at",
            headers,
        ),
    )
    save_json(
        "pv_followers.json",
        get_json(
            f"https://api.x.com/2/users/{pv_id}/followers?max_results=100"
            "&user.fields=username,name,description,public_metrics,created_at",
            headers,
        ),
    )

    # Fetch @santisiri around @PelucaVirga's pre-Nov-3 active dates + Oct 28
    ss_oldest = min(t["created_at"] for t in ss["tweets"])
    pre_dates = sorted({t["created_at"][:10] for t in pv["tweets"] if t["created_at"] < ss_oldest})
    extra = []
    for d in pre_dates:
        dt = datetime.strptime(d, "%Y-%m-%d").replace(tzinfo=timezone.utc)
        params = {
            "query": "from:santisiri",
            "start_time": (dt - timedelta(days=1)).strftime("%Y-%m-%dT00:00:00Z"),
            "end_time": (dt + timedelta(days=2)).strftime("%Y-%m-%dT00:00:00Z"),
            "max_results": "100",
            "tweet.fields": "created_at,author_id,conversation_id,in_reply_to_user_id,referenced_tweets,public_metrics,note_tweet,entities,lang",
            "expansions": "in_reply_to_user_id,referenced_tweets.id,referenced_tweets.id.author_id",
            "user.fields": "username,name",
        }
        extra.append(get_json("https://api.x.com/2/tweets/search/all?" + urllib.parse.urlencode(params), headers))
        time.sleep(1.1)
    save_json("santisiri_extra_dates.json", extra)

    save_json(
        "santisiri_oct28.json",
        get_json(
            "https://api.x.com/2/tweets/search/all?"
            + urllib.parse.urlencode(
                {
                    "query": "from:santisiri",
                    "start_time": "2026-10-28T00:00:00Z",
                    "end_time": "2026-10-29T06:00:00Z",
                    "max_results": "100",
                    "tweet.fields": "created_at,author_id,conversation_id,referenced_tweets,note_tweet,entities",
                }
            ),
            headers,
        ),
    )
    time.sleep(1.1)

    save_json(
        "to_pelucavirga.json",
        get_json(
            "https://api.x.com/2/tweets/search/all?"
            + urllib.parse.urlencode(
                {
                    "query": "(to:PelucaVirga OR @PelucaVirga) -from:PelucaVirga",
                    "start_time": "2024-05-01T00:00:00Z",
                    "max_results": "100",
                    "tweet.fields": "created_at,author_id,conversation_id,referenced_tweets,public_metrics,note_tweet",
                    "expansions": "author_id",
                    "user.fields": "username",
                }
            ),
            headers,
        ),
    )
    time.sleep(1.1)

    save_json(
        "pv_prior_history_replies.json",
        get_json(
            "https://api.x.com/2/tweets/search/all?"
            + urllib.parse.urlencode(
                {
                    "query": f"to:{pv_id}",
                    "start_time": "2024-05-24T00:00:00Z",
                    "end_time": "2026-09-20T00:00:00Z",
                    "max_results": "100",
                    "tweet.fields": "created_at,author_id,conversation_id,in_reply_to_user_id",
                }
            ),
            headers,
        ),
    )
    print("Fetch complete.")


if __name__ == "__main__":
    main()
