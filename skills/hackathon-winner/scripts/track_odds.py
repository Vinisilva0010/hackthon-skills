#!/usr/bin/env python3
"""Compare hackathon tracks by base rate. Standard library only.

Usage: track_odds.py tracks.json

The base rate treats every entry as equal. It compares tracks; it does not
predict the result of a particular project.
"""
import json
import sys


def analyse(track):
    name = track.get("name") or "unnamed"
    entries = track.get("entries")
    if isinstance(entries, bool) or not isinstance(entries, (int, float)) or entries <= 0:
        raise ValueError(f"{name}: 'entries' must be a number above 0")
    prizes = track.get("prizes") or []
    if not prizes:
        raise ValueError(f"{name}: 'prizes' is empty")
    for prize in prizes:
        if prize["count"] <= 0 or prize["usd"] < 0:
            raise ValueError(f"{name}: prize count must be above 0 and usd not negative")
    winners = sum(p["count"] for p in prizes)
    pool = sum(p["count"] * p["usd"] for p in prizes)
    return {
        "name": name,
        "winners": winners,
        "entries": entries,
        "pool": pool,
        "base_rate": min(1.0, winners / entries),
        "average_per_entry": pool / max(entries, winners),
        "source": track.get("entries_source") or "NO SOURCE",
    }


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as handle:
            rows = [analyse(t) for t in json.load(handle)["tracks"]]
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"error: {error!r}", file=sys.stderr)
        return 2
    rows.sort(key=lambda r: r["base_rate"], reverse=True)
    for r in rows:
        print(f"{r['name']}: {r['winners']} prizes for {r['entries']:g} entries, "
              f"base rate {r['base_rate']:.1%}, pool ${r['pool']:,.0f}, "
              f"average ${r['average_per_entry']:,.0f} per entry "
              f"(entries: {r['source']})")
    print("\nBase rate assumes equal entries. Use it to compare tracks, not as a chance of winning.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
