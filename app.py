"""Run with python app.py --help."""
import argparse
import json
from src.agents import CITIES
from src.orchestrator import plan


def normalize(value):
    return value.strip().lower()


def main():
    parser = argparse.ArgumentParser(description="Offline itinerary and group budget planner")
    parser.add_argument("city", type=normalize, choices=CITIES)
    parser.add_argument("--days", type=int, default=2)
    parser.add_argument("--people", type=int, default=1)
    parser.add_argument("--budget", type=int, required=True, help="Group budget in INR")
    parser.add_argument("--interest", type=normalize, choices=["mixed", "food", "history", "nature"], default="mixed")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        result = plan(args.city, args.days, args.people, args.budget, args.interest)
    except ValueError as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(result, indent=2))
        return
    print(result["city"], "| Sample estimates in INR, excluding travel to the city")
    for day, stops in enumerate(result["days"], 1):
        print(f"Day {day}", " / ".join(s["activity"] for s in stops) or "Free time")
    for category, amount in result["costs_INR"].items():
        print(f"{category:15} {amount:>8,}")
    print(f"Total {result['total_INR']:,}  |  Remaining {result['remaining_INR']:,}")


if __name__ == "__main__":
    main()
