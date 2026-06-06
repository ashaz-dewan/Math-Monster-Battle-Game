import streamlit as st
import random

# Set up the webpage layout and title
st.set_page_config(page_title="Math Monster Battle", page_icon="⚔️")
st.title("⚔️ Math Monster Battle RPG! 👹")
st.write("Solve the math problems to defeat the monster before it defeats you!")

# 1. Setup the game's memory (Session State)
if "hero_hp" not in st.session_state:
    st.session_state.hero_hp = 100
if "monster_hp" not in st.session_state:
    st.session_state.monster_hp = 100
if "num1" not in st.session_state:
    st.session_state.num1 = random.randint(2, 9)
if "num2" not in st.session_state:
    st.session_state.num2 = random.randint(2, 9)

# 2. Display Health Bars using columns
col1, col2 = st.columns(2)

with col1:
    st.subheader(f"⚔️ Hero HP: {st.session_state.hero_hp}")
    # Progress bars need a value between 0.0 and 1.0, so we divide by 100
    st.progress(max(0, st.session_state.hero_hp) / 100)

with col2:
    st.subheader(f"👹 Monster HP: {st.session_state.monster_hp}")
    st.progress(max(0, st.session_state.monster_hp) / 100)

st.write("---")

# 3. Check if the game is over
if st.session_state.monster_hp <= 0:
    st.success("🎉 VICTORY! You defeated the Math Monster! 🎉")
    st.balloons()
    if st.button("Play Again 🔄"):
        st.session_state.clear()  # Clears memory to reset game
        st.rerun()
    st.stop()  # Stops the rest of the script from loading

elif st.session_state.hero_hp <= 0:
    st.error("💀 GAME OVER! The Monster defeated you... 💀")
    if st.button("Try Again 🔄"):
        st.session_state.clear()
        st.rerun()
    st.stop()

# 4. Present the math challenge
n1 = st.session_state.num1
n2 = st.session_state.num2
correct_answer = n1 * n2

st.write(f"### 🔮 Cast your spell! Solve this problem to attack:")
user_guess = st.number_input(f"What is {n1} × {n2}?", value=0, step=1)

# 5. Attack Button Logic
if st.button("💥 ATTACK! 💥", use_container_width=True):
    if user_guess == correct_answer:
        st.session_state.monster_hp -= 20
        st.toast("🎯 Direct hit! You dealt 20 damage to the monster!", icon="⚔️")
    else:
        st.session_state.hero_hp -= 20
        st.toast(f"❌ Ouch! The monster blocked it and hit you back! (Correct answer was {correct_answer})", icon="💥")
    
    # Generate new numbers for the NEXT turn
    st.session_state.num1 = random.randint(2, 9)
    st.session_state.num2 = random.randint(2, 9)
    st.rerun()  # Refresh the page to update health bars and numbers