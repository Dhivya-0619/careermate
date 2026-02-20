import streamlit as st
import pandas as pd

# Load career data
data = pd.read_csv("career_data.csv")

st.title("🎓 CareerMate+")
st.subheader("Find your ideal career path in tech!")

# Step 1: User selects their interest
interest = st.selectbox("What are you most interested in?", data['Interest'].unique())

# Step 2: Filter and show matching careers
matches = data[data['Interest'] == interest]

for index, row in matches.iterrows():
    st.markdown(f"### 🔹 {row['Career']}")
    st.write(f"**Description:** {row['Description']}")
    st.write(f"**Skills Required:** {row['Skills']}")
    st.write(f"**Free Resources:** {row['Resources']}")
    st.markdown("---")
