import streamlit as st
import time

st.set_page_config(page_title="A Special Game ❤️", page_icon="🎮")

# ---------------- SESSION STATE ----------------
if "stage" not in st.session_state:
    st.session_state.stage = 0

if "guessed" not in st.session_state:
    st.session_state.guessed = []

if "lives" not in st.session_state:
    st.session_state.lives = 6

word = "BHAGYALAXMI"

# ---------------- HANGMAN DRAWINGS ----------------
hangman = [
"""
   -----
   |   |
       |
       |
       |
       |
=========
""",
"""
   -----
   |   |
   O   |
       |
       |
       |
=========
""",
"""
   -----
   |   |
   O   |
   |   |
       |
       |
=========
""",
"""
   -----
   |   |
   O   |
  /|   |
       |
       |
=========
""",
"""
   -----
   |   |
   O   |
  /|\\  |
       |
       |
=========
""",
"""
   -----
   |   |
   O   |
  /|\\  |
  /    |
       |
=========
""",
"""
   -----
   |   |
   O   |
  /|\\  |
  / \\  |
       |
=========
"""
]

# ---------------- INTRO ----------------
if st.session_state.stage == 0:

    st.title("🎮 A Small Game For You")

    st.write("I made this little game specially for you.")
    st.write("Complete all the stages to unlock your reward 💝")

    if st.button("Start Game ❤️"):
        st.session_state.stage = 1


# ---------------- HANGMAN ----------------
elif st.session_state.stage == 1:

    st.header("Stage 1: Hangman")

    st.write("Guess my favorite word.")

    display = ""
    for letter in word:
        if letter in st.session_state.guessed:
            display += letter + " "
        else:
            display += "_ "

    st.subheader(display)

    guess = st.text_input("Guess a letter").upper()

    if st.button("Guess"):

        if guess not in st.session_state.guessed:
            st.session_state.guessed.append(guess)

            if guess not in word:
                st.session_state.lives -= 1

    st.code(hangman[6 - st.session_state.lives])

    st.write("Lives left:", st.session_state.lives)

    if all(letter in st.session_state.guessed for letter in word):
        st.success("You guessed it! ❤️")
        time.sleep(1)
        st.session_state.stage = 2

    if st.session_state.lives == 0:
        st.error("Game Over 😭")


# ---------------- QUESTION 1 ----------------
elif st.session_state.stage == 2:

    st.header("Stage 2")

    ans = st.text_input("What nickname do you like calling me?")

    if st.button("Submit"):

        if ans.lower() == "mirror":
            st.success("Correct ❤️")
            time.sleep(1)
            st.session_state.stage = 3
        else:
            st.error("Try again")


# ---------------- QUESTION 2 ----------------
elif st.session_state.stage == 3:

    st.header("Stage 3")

    ans = st.text_input("What nickname do I call you?")

    if st.button("Submit"):

        if ans.lower() == "mimi":
            st.success("Correct ❤️")
            time.sleep(1)
            st.session_state.stage = 4
        else:
            st.error("Try again")


# ---------------- QUIZ ----------------
elif st.session_state.stage == 4:

    st.header("Stage 4: Quiz")

    q1 = st.radio("1. What is my favorite word?", ["Love", "Bhagyalaxmi", "Pizza"])
    q2 = st.radio("2. What do I call you?", ["Mimi", "Rose", "Star"])
    q3 = st.radio("3. What do you call me?", ["Mirror", "Hero", "King"])
    q4 = st.radio("4. What is this game about?", ["Fun", "Love", "Study"])
    q5 = st.radio("5. What will you get at the end?", ["Nothing", "Flowers", "Homework"])

    if st.button("Submit Quiz"):

        score = 0

        if q1 == "Bhagyalaxmi":
            score += 1
        if q2 == "Mimi":
            score += 1
        if q3 == "Mirror":
            score += 1
        if q4 == "Love":
            score += 1
        if q5 == "Flowers":
            score += 1

        if score >= 3:
            st.session_state.stage = 5
        else:
            st.error("Try again ❤️")


# ---------------- REWARD ----------------
elif st.session_state.stage == 5:

    st.balloons()

    st.title("🎁 Your Reward")

    st.markdown(
        """
        # 💐 A Flower Bouquet For You 💐

            🌸🌸🌸🌸🌸
           🌸🌹🌸🌹🌸
          🌸🌹🌹🌹🌸
           🌸🌹🌸🌹🌸
            🌸🌸🌸🌸
               ||
               ||
               ||
        """
    )

    st.success("I love you Bhagyalaxmi, my Mimi ❤️")

    st.write("You completed the whole game 😊")