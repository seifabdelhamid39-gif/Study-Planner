import streamlit as st

with st.sidebar:
  st.header("Settings")
  name = st.text_input("Your name", value="Sara")
  hours_per_day = st.slider(
      label="Study hours per day",
      min_value=1,
      max_value=12,
      value=5,
  )

st.title("Study Planner")
st.subheader(f"Hello, {name}!")

hours_per_week = hours_per_day * 7
hours_per_month = hours_per_day * 30

col1, col2 = st.columns(2)

col1.subheader("Hours per week")
col1.write(hours_per_week)

col2.subheader("Hours per month")
col2.write(hours_per_month)

if hours_per_day >= 4:
  st.success("Great job! Keep it up.")
else:
  st.info("Try to add a bit more study time each day!")