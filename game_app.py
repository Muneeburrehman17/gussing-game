import streamlit as st
import random

# Page config
st.set_page_config(page_title="Number Guessing Game", page_icon="🎮")

# Initialize session state
if 'target_number' not in st.session_state:
    st.session_state.target_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.score = 0

# Title
st.title("🎮 Number Guessing Game")
st.markdown("---")

# Game instructions
st.markdown("### 📋 Game Rules:")
st.write("- Main ne 1 se 100 ke beech mein ek number socha hai")
st.write("- Aap ko guess karna hai woh number kya hai")
st.write("- Kam attempts mein guess karne par zyada points milenge!")

# Game area
col1, col2 = st.columns([2, 1])

with col1:
    if not st.session_state.game_over:
        # Input for guess
        guess = st.number_input("Apna guess enter karein:", min_value=1, max_value=100, value=50)
        
        if st.button("🎯 Guess Submit Karein"):
            st.session_state.attempts += 1
            
            if guess == st.session_state.target_number:
                st.session_state.game_over = True
                points = max(100 - st.session_state.attempts * 10, 10)
                st.session_state.score += points
                st.success(f"🎉 Shabash! Aap ne sahi guess kiya!")
                st.success(f"Number tha: {st.session_state.target_number}")
                st.success(f"Attempts: {st.session_state.attempts}")
                st.success(f"Points earned: {points}")
            elif guess < st.session_state.target_number:
                st.warning("📈 Thoda aur bada number try karein!")
            else:
                st.warning("📉 Thoda chota number try karein!")
    
    else:
        st.success("🏆 Game Complete!")
        if st.button("🔄 Naya Game Start Karein"):
            st.session_state.target_number = random.randint(1, 100)
            st.session_state.attempts = 0
            st.session_state.game_over = False
            st.rerun()

with col2:
    # Stats
    st.markdown("### 📊 Stats")
    st.metric("Attempts", st.session_state.attempts)
    st.metric("Total Score", st.session_state.score)
    
    # Hint system
    if st.session_state.attempts > 5 and not st.session_state.game_over:
        if st.button("💡 Hint Chahiye?"):
            target = st.session_state.target_number
            if target <= 25:
                st.info("Hint: Number 25 se chota hai")
            elif target <= 50:
                st.info("Hint: Number 25-50 ke beech mein hai")
            elif target <= 75:
                st.info("Hint: Number 50-75 ke beech mein hai")
            else:
                st.info("Hint: Number 75 se bada hai")

# Footer
st.markdown("---")
st.markdown("Made with ❤️ using Streamlit")