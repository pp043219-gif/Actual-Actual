import streamlit as st

# Title
st.title("Phase II: Fun Quiz 🎉")
st.subheader("BuzzFeed-style Quiz by Priyesh Patel")

st.write("""
Welcome to my quiz! Answer the following questions to find out more about your personality 
and preferences.  
""")

# --- Q1: Radio Button ---
st.image("Images/jelly.jpg", caption="Pick your favorite color jellyfish!", width=250)
color = st.radio(  # NEW
    "1. What is your favorite color?",
    ["Red", "Blue", "Green", "Yellow", "Purple"]
)

# --- Q2: Selectbox ---
st.image("Images/cook.jpg", caption="Which food do you prefer?", width=250)
food = st.selectbox(  # NEW
    "2. Pick a meal:",
    ["Pizza", "Sushi", "Burger", "Pasta"]
)

# --- Q3: Multiselect ---
st.image("Images/cleaner.jpg", caption="Choose some hobbies!", width=250)
hobbies = st.multiselect(  # NEW
    "3. Which of these hobbies do you enjoy? (Select all that apply)",
    ["Reading", "Gaming", "Cooking", "Traveling", "Sports"]
)

# --- Q4: Slider ---
st.image("Images/puff.jpg", caption="Rate Mrs. Puff's driving school 😂", width=250)
rating = st.slider(  # NEW
    "4. On a scale of 1–10, how good are your driving skills?",
    1, 10, 5
)

# --- Q5: Number Input ---
age = st.number_input(  # NEW
    "5. How old are you?",
    min_value=1, max_value=120, step=1
)

# --- Results Section ---
st.subheader("🎯 Your Quiz Results")

if st.button("Submit Quiz"):
    st.success("Thanks for completing the quiz!")

    st.write(f"- Your favorite color: **{color}**")
    st.write(f"- Your favorite food: **{food}**")
    st.write(f"- Your hobbies: **{', '.join(hobbies) if hobbies else 'None selected'}**")
    st.write(f"- Driving skill rating: **{rating}/10**")
    st.write(f"- Your age: **{age}**")

    st.balloons()
