# Multiagent Travel Planner

Build an offline itinerary for Indore, Jaipur or Udaipur with a fixed group budget. Python 3.10+ and the standard library are enough.

```bash
python app.py Indore --days 2 --people 2 --budget 6000
python app.py Jaipur --interest history --budget 5500 --json
python -m unittest -v
```

The first example allocates INR 1,400 for a room, 2,000 for meals, 1,200 for local transport and 200 for admissions. That leaves INR 1,200 for the group.

## Architecture

```mermaid
flowchart TD
    A[CLI: app.py] --> B[Validate and normalize inputs]
    B --> C[Orchestrator: plan]
    C --> D[Budget agent]
    C --> E[Route agent]
    D --> F[Essential costs]
    E --> G[Enumerate feasible activity combinations]
    F --> H[Available admission budget]
    H --> G
    G --> I[Distribute stops across days]
    I --> J[JSON or terminal report]
```

The agents are deterministic Python functions, not hosted LLM services. The route agent evaluates combinations from the local city catalog and ranks them by preferred-stop count, total stops, then lower admission cost. The orchestrator owns input validation, group-budget accounting and day allocation.

## Verification

Run the complete standard-library test suite:

```bash
python -m unittest -v
```

The invariant tests cover 576 combinations of city, duration, group size, preference and extra budget. The separate budget-grid tests cover another 144 combinations. These checks verify cost reconciliation, non-negative remaining budget, unique stops and the two-stop-per-day capacity.

## How the decision works

The budget agent reserves essential spending for 1–12 travellers sharing rooms in pairs. The activity agent evaluates up to 64 subsets of six stops. It maximizes preferred activities first, then the number of stops, then minimizes admission costs. Choose food, history, nature or mixed. The orchestrator distributes selected stops over 1–3 days and reports any funding shortfall.

These are deterministic rules with sample prices. Check current fees, distances and opening hours separately. Travel to the city is excluded. No external API, LLM or booking service is used.

Additional focused tests cover preference selection, exact budget thresholds, shortfalls, invalid input and CLI normalization.
