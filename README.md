# 🏎️ Formula 1 Race Strategy & Tyre Degradation Simulator

A Python-based race strategy optimizer and Monte Carlo simulator modeling Formula 1 stint degradation, fuel-burn weight reduction, non-linear tyre cliff behavior, and Safety Car pit-stop windows.

## 🚀 Key Features
- **Physics-Based Lap Time Model:** Simulates compound base pace (`SOFT`, `MEDIUM`, `HARD`), linear wear, fuel-load lap time gain (`-0.035s/lap`), and quadratic **tyre cliff** degradation past compound endurance thresholds.
- **Grid Search Pit-Lap Optimizer:** Evaluates all feasible pit-stop laps to identify global minimum race times across tyre compound combinations.
- **Monte Carlo Safety Car Simulation (500+ Races):** Models stochastic Safety Car deployments (reducing pit-lane time loss from `22s` to `11s`) to compare mean, best-case, and worst-case race durations.

## 🛠️ Tech Stack
- **Python 3** (`NumPy`, `Pandas`, `Matplotlib`)
- **Jupyter Notebook / Google Colab**

## 📊 Sample Insights (Monza 53-Lap Race Model)
- `SOFT (23) → MEDIUM (30)` achieved the fastest mean race time (`4340.03s`), with best-case Safety Car timing dropping total time to `4328.06s`.
- `2-Stop (SOFT → MEDIUM → SOFT)` outperformed conservative `1-Stop (MEDIUM → HARD)` by avoiding non-linear tyre cliff penalties and doubling Safety Car pit-window opportunities.
![F1 Strategy Dashboard](f1_strategy_dashboard.png)
