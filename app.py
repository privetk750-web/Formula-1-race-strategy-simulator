import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="F1 Strategy Simulator", page_icon="🏎️", layout="wide")

st.title("🏎️ Formula 1 Race Strategy & Tyre Simulator")
st.write("Выберите трассу, пилота и стратегию пит-стопов, чтобы рассчитать итоговое время гонки.")

# --- БОКОВАЯ ПАНЕЛЬ С ВЫБОРОМ ДЛЯ ПОЛЬЗОВАТЕЛЯ ---
st.sidebar.header("⚙️ Настройки гонки")

tracks = {
    "Monza (Италия — скоростная)":      {"laps": 53, "base": 81.5, "deg_mult": 0.9, "pit_loss": 22.0},
    "Silverstone (Великобритания)":    {"laps": 52, "base": 88.2, "deg_mult": 1.3, "pit_loss": 20.5},
    "Shanghai (Китай — SJTU Home GP)": {"laps": 56, "base": 94.8, "deg_mult": 1.2, "pit_loss": 21.5},
    "Monaco (Монако — минимум износа)": {"laps": 78, "base": 73.4, "deg_mult": 0.5, "pit_loss": 19.0}
}

drivers = {
    "Max Verstappen (VER)": -0.25,
    "Charles Leclerc (LEC)": -0.20,
    "Lando Norris (NOR)": -0.22,
    "Oscar Piastri (PIA)": -0.18,
    "Lewis Hamilton (HAM)": -0.15
}

selected_track = st.sidebar.selectbox("Выберите трассу:", list(tracks.keys()))
selected_driver = st.sidebar.selectbox("Выберите гонщика:", list(drivers.keys()))
sc_prob = st.sidebar.slider("Вероятность Safety Car (%):", 0, 100, 60) / 100.0

st.sidebar.subheader("Выбор шин")
tyre_1 = st.sidebar.selectbox("1-й отрезок (Старт):", ["SOFT", "MEDIUM", "HARD"], index=1)
tyre_2 = st.sidebar.selectbox("2-й отрезок (После пит-стопа):", ["SOFT", "MEDIUM", "HARD"], index=2)

track_info = tracks[selected_track]
driver_bonus = drivers[selected_driver]
total_laps = track_info["laps"]

pit_lap = st.sidebar.slider("Круг заезда на пит-стоп:", 5, total_laps - 5, total_laps // 2)

# --- ФИЗИЧЕСКАЯ МОДЕЛЬ ---
tyre_specs = {
    "SOFT":   (-0.6, 0.085 * track_info["deg_mult"], 20, 0.045),
    "MEDIUM": (0.0,  0.050 * track_info["deg_mult"], 30, 0.025),
    "HARD":   (+0.6, 0.028 * track_info["deg_mult"], 45, 0.015)
}

def simulate_custom_race(t1, t2, p_lap, sc_lap=None):
    stints = [(t1, p_lap), (t2, total_laps - p_lap)]
    lap_times = []
    current_lap = 1
    for idx, (comp, length) in enumerate(stints):
        offset, deg, cliff, cliff_pen = tyre_specs[comp]
        for age in range(1, length + 1):
            fuel = -0.035 * current_lap
            wear = deg * age + (cliff_pen * ((age - cliff) ** 2) if age > cliff else 0)
            t = track_info["base"] + driver_bonus + offset + fuel + wear
            if idx > 0 and age == 1:
                t += (track_info["pit_loss"] * 0.5) if (sc_lap and abs(current_lap - sc_lap) <= 1) else track_info["pit_loss"]
            lap_times.append(t)
            current_lap += 1
    return lap_times

# --- РАСЧЁТ И ВЫВОД РЕЗУЛЬТАТОВ ---
laps_list = simulate_custom_race(tyre_1, tyre_2, pit_lap)
total_time = sum(laps_list)

# Монте-Карло (300 симуляций)
np.random.seed(42)
mc_times = []
for _ in range(300):
    sc = np.random.randint(10, total_laps - 5) if np.random.rand() < sc_prob else None
    mc_times.append(sum(simulate_custom_race(tyre_1, tyre_2, pit_lap, sc_lap=sc)))

col1, col2, col3 = st.columns(3)
col1.metric("Пилот и трасса", f"{selected_driver.split()[1]} • {selected_track.split()[0]}")
col2.metric("Время гонки (без SC)", f"{total_time:.2f} сек")
col3.metric("Среднее время (Монте-Карло)", f"{np.mean(mc_times):.2f} сек")

# График темпа по кругам
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(range(1, total_laps + 1), laps_list, color="#e10600", linewidth=2)
ax.axvline(pit_lap, color="black", linestyle="--", label=f"Пит-стоп (круг {pit_lap}: {tyre_1} → {tyre_2})")
ax.set_title(f"Темп по кругам: {selected_driver} — {selected_track}")
ax.set_xlabel("Номер круга")
ax.set_ylabel("Время круга (сек)")
ax.legend()
ax.grid(True, alpha=0.3)
st.pyplot(fig)
