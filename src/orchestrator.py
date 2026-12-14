from .agents import CITIES, budget_agent, route_agent


def plan(city, days, people, budget, interest="mixed"):
    if not isinstance(city, str) or not isinstance(interest, str):
        raise ValueError("Choose a supported city and interest.")
    city = city.strip().lower()
    interest = interest.strip().lower()
    if city not in CITIES or interest not in ("mixed", "food", "history", "nature"):
        raise ValueError("Choose a supported city and interest.")
    if any(type(value) is not int for value in (days, people, budget)) or not (
            1 <= days <= 3 and 1 <= people <= 12 and budget > 0):
        raise ValueError("Use 1–3 days, 1–12 people and a positive whole INR budget.")
    costs = budget_agent(days, people)
    available = budget - sum(costs.values())
    if available < 0:
        raise ValueError(f"Increase group budget by INR {-available} for essentials.")
    stops = route_agent(city, days, interest, available // people)
    costs["admissions"] = people * sum(stop[2] for stop in stops)
    itinerary = [[] for _ in range(days)]
    for i, (name, _, fee) in enumerate(stops):
        itinerary[i % days].append({"activity": name, "group_INR": fee * people})
    return {"city": city.title(), "days": itinerary, "costs_INR": costs,
            "total_INR": sum(costs.values()), "remaining_INR": budget - sum(costs.values())}
