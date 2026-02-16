import streamlit as st
import random

# Page configuration
st.set_page_config(
    page_title="Rock Paper Scissors",
    page_icon="✂️",
    layout="centered"
)

# Initialize session state
if 'player_score' not in st.session_state:
    st.session_state.player_score = 0
if 'computer_score' not in st.session_state:
    st.session_state.computer_score = 0
if 'rounds_played' not in st.session_state:
    st.session_state.rounds_played = 0
if 'last_result' not in st.session_state:
    st.session_state.last_result = None

# Game logic
def determine_winner(player_choice, computer_choice):
    """Determine the winner of a round"""
    if player_choice == computer_choice:
        return "tie"
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "paper" and computer_choice == "rock") or \
         (player_choice == "scissors" and computer_choice == "paper"):
        return "player"
    else:
        return "computer"

def get_emoji(choice):
    """Get emoji for choice"""
    emoji_map = {
        "rock": "🪨",
        "paper": "📄",
        "scissors": "✂️"
    }
    return emoji_map.get(choice, "")

# Title and description
st.title("🪨📄✂️ Rock Paper Scissors")
st.markdown("---")

# Score display
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Your Score", st.session_state.player_score)
with col2:
    st.metric("Rounds Played", st.session_state.rounds_played)
with col3:
    st.metric("Computer Score", st.session_state.computer_score)

st.markdown("---")

# Game area
st.subheader("Make Your Choice")

# Player choice buttons
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🪨 Rock", use_container_width=True, key="rock"):
        player_choice = "rock"
        computer_choice = random.choice(["rock", "paper", "scissors"])
        result = determine_winner(player_choice, computer_choice)
        
        st.session_state.rounds_played += 1
        if result == "player":
            st.session_state.player_score += 1
        elif result == "computer":
            st.session_state.computer_score += 1
        
        st.session_state.last_result = {
            "player": player_choice,
            "computer": computer_choice,
            "result": result
        }
        st.rerun()

with col2:
    if st.button("📄 Paper", use_container_width=True, key="paper"):
        player_choice = "paper"
        computer_choice = random.choice(["rock", "paper", "scissors"])
        result = determine_winner(player_choice, computer_choice)
        
        st.session_state.rounds_played += 1
        if result == "player":
            st.session_state.player_score += 1
        elif result == "computer":
            st.session_state.computer_score += 1
        
        st.session_state.last_result = {
            "player": player_choice,
            "computer": computer_choice,
            "result": result
        }
        st.rerun()

with col3:
    if st.button("✂️ Scissors", use_container_width=True, key="scissors"):
        player_choice = "scissors"
        computer_choice = random.choice(["rock", "paper", "scissors"])
        result = determine_winner(player_choice, computer_choice)
        
        st.session_state.rounds_played += 1
        if result == "player":
            st.session_state.player_score += 1
        elif result == "computer":
            st.session_state.computer_score += 1
        
        st.session_state.last_result = {
            "player": player_choice,
            "computer": computer_choice,
            "result": result
        }
        st.rerun()

# Display last result
if st.session_state.last_result:
    st.markdown("---")
    st.subheader("Last Round Result")
    
    result = st.session_state.last_result
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        st.markdown(f"### You chose:")
        st.markdown(f"# {get_emoji(result['player'])}")
        st.caption(result['player'].title())
    
    with col2:
        st.markdown(f"### Computer chose:")
        st.markdown(f"# {get_emoji(result['computer'])}")
        st.caption(result['computer'].title())
    
    with col3:
        st.markdown(f"### Result:")
        if result['result'] == "tie":
            st.markdown(f"# 🤝")
            st.success("It's a tie!")
        elif result['result'] == "player":
            st.markdown(f"# 🎉")
            st.success("You win!")
        else:
            st.markdown(f"# 😔")
            st.error("Computer wins!")

# Reset button
st.markdown("---")
if st.button("🔄 Reset Scores", use_container_width=True):
    st.session_state.player_score = 0
    st.session_state.computer_score = 0
    st.session_state.rounds_played = 0
    st.session_state.last_result = None
    st.rerun()

# Footer
st.markdown("---")
st.caption("Made with ❤️ using Streamlit")
