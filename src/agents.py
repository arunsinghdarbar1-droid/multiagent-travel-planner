"""Deterministic planning agents. All amounts are sample INR estimates."""
# Activity, interest, estimated admission per traveller.
CITIES = {
    "indore": [
        ("Rajwada", "history", 100), ("Sarafa evening food walk", "food", 0),
        ("Lal Bagh Palace", "history", 100), ("Regional Park", "nature", 100),
        ("Chappan Dukan", "food", 0), ("Pipliyapala lake walk", "nature", 0),
    ],
    "jaipur": [
        ("Amber Fort", "history", 250), ("Johari Bazaar", "food", 0),
        ("Hawa Mahal", "history", 100), ("Jal Mahal viewpoint", "nature", 0),
        ("Masala Chowk", "food", 50), ("Central Park", "nature", 0),
    ],
    "udaipur": [
        ("City Palace", "history", 400), ("Fateh Sagar", "nature", 0),
        ("Jagdish Temple", "history", 0), ("Sukhadia Circle", "food", 0),
        ("Saheliyon Ki Bari", "nature", 100), ("Old city food walk", "food", 0),
    ],
}


def budget_agent(days, people):
    """Estimate essentials for 1–3 days and 1–12 travellers."""
    if type(days) is not int or not 1 <= days <= 3:
        raise ValueError("days must be a whole number from 1 to 3.")
    if type(people) is not int or not 1 <= people <= 12:
        raise ValueError("people must be a whole number from 1 to 12.")
    return {"rooms": 1400 * ((people + 1) // 2) * (days - 1),
            "meals": 500 * people * days, "local travel": 300 * people * days}


def route_agent(city, days, interest, allowance):
    """Maximize preferred stops, then total stops, then minimize fees."""
    from itertools import combinations

    if not isinstance(city, str) or not isinstance(interest, str):
        raise ValueError("Choose a supported city and interest.")
    city, interest = city.strip().lower(), interest.strip().lower()
    if city not in CITIES or interest not in ("mixed", "food", "history", "nature"):
        raise ValueError("Choose a supported city and interest.")
    if type(days) is not int or not 1 <= days <= 3:
        raise ValueError("days must be a whole number from 1 to 3.")
    if type(allowance) is not int or allowance < 0:
        raise ValueError("allowance must be a non-negative whole INR amount.")

    choices = CITIES[city]
    feasible = (group for size in range(2 * days + 1)
                for group in combinations(choices, size)
                if sum(stop[2] for stop in group) <= allowance)
    return max(feasible, key=lambda group: (
        sum(stop[1] == interest for stop in group), len(group),
        -sum(stop[2] for stop in group)))
