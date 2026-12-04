"""


"""



"""
NovaTel Gamified Analytics Dashboard

Installation:
    uv add streamlit pandas plotly

Execution:
    uv run python gamification.py
"""

import subprocess
import sys
import time

import pandas as pd
import plotly.express as px
import streamlit as st


# ==========================================
# SESSION STATE
# ==========================================

def initialize():

    defaults = {
        "xp": 0,
        "missions": 0,
        "completed": []
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reward(mission, points):

    if mission not in st.session_state.completed:

        st.session_state.xp += points
        st.session_state.missions += 1
        st.session_state.completed.append(mission)

        st.success(f"Mission completed! +{points} XP")
        st.balloons()

    else:
        st.info("You have already completed this mission.")


# ==========================================
# 1. POINTS AND EXPERIENCE
# ==========================================

def points_game():

    st.header("Mission 1: Revenue Analysis")

    df = pd.read_csv("dataset/transactions.csv")

    revenue = df.groupby(
        "region", as_index=False
    )["revenue"].sum()

    fig = px.bar(
        revenue,
        x="region",
        y="revenue",
        color="region",
        title="Revenue by Region"
    )

    st.plotly_chart(fig)

    correct = revenue.loc[
        revenue.revenue.idxmax(), "region"
    ]

    answer = st.radio(
        "Which region generates the most revenue?",
        revenue.region.tolist()
    )

    if st.button("Submit answer"):

        if answer == correct:
            reward("revenue", 100)
        else:
            st.error("Incorrect. Examine the chart again.")


# ==========================================
# 2. LEVELS AND PROGRESSION
# ==========================================

def level_game():

    st.header("Analyst Career Progression")

    xp = st.session_state.xp

    level = xp // 300 + 1

    st.metric("Experience Points", xp)
    st.metric("Current Level", level)

    st.progress((xp % 300) / 300)

    st.write(f"{xp % 300} / 300 XP to next level")

    if level >= 4:
        st.success("Expert Analyst")

    elif level >= 3:
        st.success("Senior Analyst")

    elif level >= 2:
        st.info("Junior Analyst")

    else:
        st.info("Trainee")

    fig = px.bar(
        x=["Current XP", "Next Level"],
        y=[xp, level * 300],
        color=["Current XP", "Next Level"],
        title="Career Progression"
    )

    st.plotly_chart(fig)


# ==========================================
# 3. BADGES AND ACHIEVEMENTS
# ==========================================

def badge_game():

    st.header("Achievements")

    missions = st.session_state.missions

    st.metric("Completed Missions", missions)

    achievements = [
        (1, "🥉", "First Mission"),
        (2, "🥈", "Data Explorer"),
        (3, "🥇", "Business Intelligence Expert"),
        (4, "🏆", "NovaTel Champion")
    ]

    cols = st.columns(4)

    for col, achievement in zip(cols, achievements):

        required, icon, name = achievement

        with col:

            if missions >= required:
                st.title(icon)
                st.success(name)

            else:
                st.title("🔒")
                st.write(name)

            st.caption(f"Requires {required} missions")


# ==========================================
# 4. LEADERBOARD
# ==========================================

def leaderboard_game():

    st.header("NovaTel Leaderboard")

    df = pd.DataFrame({
        "Analyst": [
            "Maria",
            "John",
            "Helen",
            "George",
            "You"
        ],
        "XP": [
            300,
            150,
            600,
            450,
            st.session_state.xp
        ]
    })

    df = df.sort_values(
        "XP", ascending=False
    ).reset_index(drop=True)

    df.index += 1

    st.dataframe(df)

    fig = px.bar(
        df,
        x="XP",
        y="Analyst",
        orientation="h",
        color="XP",
        text="XP",
        title="Analyst Rankings"
    )

    fig.update_yaxes(autorange="reversed")

    st.plotly_chart(fig)


# ==========================================
# 5. BUSINESS DETECTIVE
# ==========================================

def detective_game():

    st.header("Mission 2: Network Investigation")

    st.info(
        "Customers are reporting network problems. "
        "Identify the region with the highest "
        "recorded network latency."
    )

    df = pd.read_csv("dataset/network.csv")

    fig = px.box(
        df,
        x="region",
        y="latency_ms",
        color="region",
        title="Network Latency Distribution"
    )

    st.plotly_chart(fig)

    correct = df.loc[
        df.latency_ms.idxmax(), "region"
    ]

    answer = st.selectbox(
        "Which region should we investigate?",
        df.region.unique()
    )

    if st.button("Complete investigation"):

        if answer == correct:
            reward("network", 200)

        else:
            st.error("Incorrect. Investigate further.")


# ==========================================
# 6. TIME CHALLENGE
# ==========================================

def time_game():

    st.header("Mission 3: Financial Time Challenge")

    df = pd.read_csv("dataset/transactions.csv")

    revenue = df.revenue.sum()

    st.metric("Total Revenue", f"€{revenue:,.2f}")

    if st.button("Start challenge"):
        st.session_state.start = time.time()

    if "start" in st.session_state:

        st.write(
            "Calculate 10% of the total company revenue."
        )

        answer = st.number_input(
            "Your answer (€)",
            min_value=0.0,
            step=100.0,
            format="%.2f"
        )

        if st.button("Submit calculation"):

            elapsed = time.time() - st.session_state.start

            correct = revenue * 0.10

            if abs(answer - correct) <= 1:

                points = max(
                    50, 500 - int(elapsed * 10)
                )

                st.write(
                    f"Completion time: {elapsed:.1f} seconds"
                )

                reward("time", points)

            else:
                st.error("Incorrect calculation.")


# ==========================================
# 7. BUSINESS STRATEGY SIMULATION
# ==========================================

def strategy_game():

    st.header("Mission 4: Maximise Profit")

    st.info(
        "Your objective is to achieve a simulated "
        "profit of at least €280,000."
    )

    marketing = st.slider(
        "Marketing budget (€)",
        0, 100000, 20000, step=1000
    )

    service = st.slider(
        "Customer service budget (€)",
        0, 100000, 20000, step=1000
    )

    revenue = (
        500000
        + 4 * marketing
        + 3 * service
        - 0.00004 * marketing**2
        - 0.00003 * service**2
    )

    cost = 300000 + marketing + service

    profit = revenue - cost

    col1, col2, col3 = st.columns(3)

    col1.metric("Revenue", f"€{revenue:,.0f}")
    col2.metric("Cost", f"€{cost:,.0f}")
    col3.metric("Profit", f"€{profit:,.0f}")

    progress = max(0.0, min(profit / 280000, 1.0))

    st.progress(progress)

    df = pd.DataFrame({
        "Indicator": ["Revenue", "Cost", "Profit"],
        "Amount": [revenue, cost, profit]
    })

    fig = px.bar(
        df,
        x="Indicator",
        y="Amount",
        color="Indicator",
        text_auto=".0f",
        title="Simulated Financial Performance"
    )

    st.plotly_chart(fig)

    if profit >= 280000:
        st.success("Profit target achieved!")

    else:
        st.warning("Adjust your investment allocation.")

    if st.button("Submit strategy"):

        if profit >= 280000:
            reward("strategy", 300)

        else:
            st.error("The profit target has not been achieved.")


# ==========================================
# MAIN DASHBOARD
# ==========================================

def main():

    st.set_page_config(
        page_title="NovaTel Gamification",
        page_icon="🎮",
        layout="wide"
    )

    initialize()

    st.title("🎮 NovaTel Gamified Analytics")

    # Global KPIs

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Experience Points",
        st.session_state.xp
    )

    col2.metric(
        "Level",
        st.session_state.xp // 300 + 1
    )

    col3.metric(
        "Completed Missions",
        f"{st.session_state.missions}/4"
    )

    col4.metric(
        "Completion",
        f"{st.session_state.missions / 4:.0%}"
    )

    st.divider()

    # Navigation

    games = {
        "💰 Revenue Analysis": points_game,
        "📈 Career Progression": level_game,
        "🏅 Achievements": badge_game,
        "🏆 Leaderboard": leaderboard_game,
        "🔍 Network Investigation": detective_game,
        "⏱️ Time Challenge": time_game,
        "🎯 Strategy Simulator": strategy_game
    }

    st.sidebar.header("Game Navigation")

    selected = st.sidebar.radio(
        "Select activity",
        list(games.keys())
    )

    st.sidebar.divider()

    st.sidebar.write("Overall progress")

    st.sidebar.progress(
        st.session_state.missions / 4
    )

    if st.sidebar.button("Reset Game"):

        st.session_state.xp = 0
        st.session_state.missions = 0
        st.session_state.completed = []
        st.session_state.pop("start", None)

        st.rerun()

    # Execute selected activity

    games[selected]()


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    if st.runtime.exists():
        main()

    else:
        subprocess.run(
            [
                sys.executable,
                "-m",
                "streamlit",
                "run",
                __file__
            ],
            check=False
        )
