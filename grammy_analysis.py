# grammy_analysis.py
# Grammy Website Performance Analysis
# Author: Mohamed Toure
# Temple University | Cybersecurity
#
# This project analyzes website engagement before and after
# the Recording Academy split Grammy.com and RecordingAcademy.com
# into separate websites.

import pandas as pd
import plotly.express as px

# --------------------------------------------------
# Load datasets
# --------------------------------------------------

grammys = pd.read_csv("datasets/grammys_live_web_analytics.csv")
recording = pd.read_csv("datasets/ra_live_web_analytics.csv")

print("Grammy Dataset")
print(grammys.head())

print("\nRecording Academy Dataset")
print(recording.head())

# --------------------------------------------------
# Daily Visitors
# --------------------------------------------------

fig = px.line(
    grammys,
    x="date",
    y="visitors",
    title="Daily Visitors to Grammy.com"
)

fig.show()

# --------------------------------------------------
# Awards Night Comparison
# --------------------------------------------------

print("\nAverage Visitors")

print(
    grammys.groupby("awards_night")["visitors"].mean()
)

# --------------------------------------------------
# Split Website Data
# --------------------------------------------------

combined_site = grammys[
    grammys["date"] < "2022-02-01"
].copy()

grammy_site = grammys[
    grammys["date"] >= "2022-02-01"
].copy()

print("\nCombined Site Shape")
print(combined_site.shape)

# --------------------------------------------------
# Pages Per Session
# --------------------------------------------------

frames = [
    combined_site,
    grammy_site,
    recording
]

for frame in frames:
    frame["pages_per_session"] = (
        frame["pageviews"] /
        frame["sessions"]
    )

titles = [
    "Combined Site",
    "Grammys",
    "Recording Academy"
]

for title, frame in zip(titles, frames):

    fig = px.line(
        frame,
        x="date",
        y="pages_per_session",
        title=f"Pages per Session - {title}"
    )

    fig.show()

# --------------------------------------------------
# Bounce Rate Function
# --------------------------------------------------

def bounce_rate(df):

    bounced = df["bounced_sessions"].sum()
    sessions = df["sessions"].sum()

    return bounced / sessions * 100


print("\nBounce Rates")

for title, frame in zip(titles, frames):

    print(
        f"{title}: {bounce_rate(frame):.2f}%"
    )

# --------------------------------------------------
# Average Time on Site
# --------------------------------------------------

print("\nAverage Session Duration")

for title, frame in zip(titles, frames):

    avg = frame["avg_session_duration_secs"].mean()

    print(
        f"{title}: {avg:.2f} seconds"
    )

# --------------------------------------------------
# Age Demographics
# --------------------------------------------------

age_grammys = pd.read_csv(
    "datasets/grammys_age_demographics.csv"
)

age_recording = pd.read_csv(
    "datasets/tra_age_demographics.csv"
)

age_grammys["website"] = "Grammys"
age_recording["website"] = "Recording Academy"

age_df = pd.concat(
    [age_grammys, age_recording]
)

fig = px.bar(
    age_df,
    x="age_group",
    y="pct_visitors",
    color="website",
    barmode="group",
    title="Age Demographics"
)

fig.show()

# --------------------------------------------------
# Device Distribution
# --------------------------------------------------

desktop = pd.read_csv(
    "datasets/desktop_users.csv"
)

mobile = pd.read_csv(
    "datasets/mobile_users.csv"
)

desktop = desktop.rename(
    columns={"visitors": "desktop_visitors"}
).drop(columns="segment")

mobile = mobile.rename(
    columns={"visitors": "mobile_visitors"}
).drop(columns="segment")

segments = pd.merge(
    desktop,
    mobile,
    on="date"
)

segments["total_visitors"] = (
    segments["desktop_visitors"] +
    segments["mobile_visitors"]
)

filtered = segments[
    segments["date"] >= "2023-04-01"
]

desktop_pct = (
    filtered["desktop_visitors"].sum()
    / filtered["total_visitors"].sum()
) * 100

mobile_pct = (
    filtered["mobile_visitors"].sum()
    / filtered["total_visitors"].sum()
) * 100

print("\nTraffic Distribution")

print(f"Desktop: {desktop_pct:.2f}%")
print(f"Mobile: {mobile_pct:.2f}%")

print("\nAnalysis Complete.")