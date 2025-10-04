import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Jay's Monopoly Tracker", layout="wide")
st.title("🎩 WELCOME TO JAY'S MONOPOLY")

# --- Player setup ---
name = st.text_input("Name:", "Jay")

# --- Session state for money ---
if "cash" not in st.session_state:
    st.session_state.cash = 1500
if "history" not in st.session_state:
    st.session_state.history = [st.session_state.cash]

st.markdown("### 💰 Cash Controls")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("➕ Add Cash"):
        st.session_state.cash += 100
with col2:
    if st.button("➖ Remove Cash"):
        st.session_state.cash = max(0, st.session_state.cash - 100)
with col3:
    new_value = st.number_input("Set Cash =", value=st.session_state.cash, step=10)
    if st.button("✅ Update Cash"):
        st.session_state.cash = int(new_value)

# Update history
st.session_state.history.append(st.session_state.cash)

st.subheader(f"💵 Liquid Cash: £{st.session_state.cash}")
st.subheader(f"🌐 Net Worth: £{st.session_state.cash} (for now same as cash)")

# --- Chart ---
fig, ax = plt.subplots()
ax.plot(st.session_state.history, marker="o")
ax.set_xlabel("Turn")
ax.set_ylabel("Money (£)")
ax.set_title("Net Worth Over Time")
st.pyplot(fig)
