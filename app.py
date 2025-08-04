import streamlit as st
import requests

st.title("Product Transparency Assistant")
st.subheader("Enter Product Details")

# Input fields
product_name = st.text_input("Product Name")
category = st.text_input("Category / Description")
ingredients = st.text_input("Ingredients (optional)", "")
origin = st.text_input("Country of Origin (optional)", "")
certifications = st.text_input("Certifications (optional)", "")

# Button to trigger API call
if st.button("Generate Follow-Up Questions"):
    # Construct payload correctly
    payload = {
        "product_name": product_name,
        "category": category,
        "ingredients": ingredients,
        "origin": origin,
        "certifications": certifications
    }

    try:
        response = requests.post("http://localhost:8000/generate-questions", json=payload)

        if response.status_code == 200:
            result = response.json()

            # Extract the nested list of questions correctly
            follow_up_questions = result.get("follow_up_questions", {}).get("follow_up_questions", [])

            # Debug print to check what's returned
            st.write("🔍 Raw Questions:", follow_up_questions)

            if follow_up_questions:
                st.subheader("Here are some follow-up questions to clarify the product:")
                for question in follow_up_questions:
                    st.write("- " + question)
            else:
                st.info("No follow-up questions were generated.")
        else:
            st.error(f"Failed to generate questions. Status code: {response.status_code}")
    except Exception as e:
        st.error(f"Error communicating with API: {e}")
