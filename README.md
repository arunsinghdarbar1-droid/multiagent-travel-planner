# Multiagent Travel Planner

Build an offline itinerary for Indore, Jaipur or Udaipur with a fixed group budget. Python 3.10+ and the standard library are enough.

```bash
python app.py Indore --days 2 --people 2 --budget 6000
python app.py Jaipur --interest history --budget 5500 --json
python -m unittest -v
```

The first example allocates INR 1,400 for a room, 2,000 for meals, 1,200 for local transport and 200 for admissions. That leaves INR 1,200 for the group.

## How the decision works

The budget agent reserves essential spending for 1–12 travellers sharing rooms in pairs. The activity agent evaluates up to 64 subsets of six stops. It maximizes preferred activities first, then the number of stops, then minimizes admission costs. Choose food, history, nature or mixed. The orchestrator distributes selected stops over 1–3 days and reports any funding shortfall.

These are deterministic rules with sample prices. Check current fees, distances and opening hours separately. Travel to the city is excluded. No external API, LLM or booking service is used.

Tests exercise 144 city, duration, group size and budget combinations, plus preference, shortfall and invalid input cases.
