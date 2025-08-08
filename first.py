# import openai
# import os
# from dotenv import load_dotenv

# # Load your .env file where your OpenAI API key is stored
# load_dotenv()
# openai.api_key = os.getenv("OPENAI_API_KEY")

# def generate_skill_matrix(career_name):
#     prompt = f"""
# You are a career analyst. Generate a career skill matrix for the following career:
# Career: {career_name}

# Output format must be:
# Skill Area | Importance (%) [Make sure total = 100% and return as markdown table]

# Make sure it's dynamic, relevant to the specific career, and based on industry standards.
#     """

#     response = openai.ChatCompletion.create(
#         model="gpt-4o",  # Or gpt-3.5-turbo if you want faster/cheaper
#         messages=[
#             {"role": "system", "content": "You are a helpful assistant that creates detailed skill matrices."},
#             {"role": "user", "content": prompt}
#         ],
#         temperature=0.7
#     )

#     return response['choices'][0]['message']['content']

# if __name__ == "__main__":
#     career = input("Enter a career name (e.g., Game Developer, Data Scientist, UI/UX Designer): ")
#     matrix = generate_skill_matrix(career)
#     print("\nGenerated Career Skill Matrix:\n")
#     print(matrix)

# working code 

# from openai import OpenAI
# import os
# from dotenv import load_dotenv
# load_dotenv()
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# def generate_career_matrix(career):
#     prompt = f"""
# You are an expert career advisor.

# Generate a detailed career matrix in markdown format for: **{career}**

# Table must have 3 columns:
# | Category | Details | Weightage (%) |

# ✅ Guidelines:
# - Include categories like: What is it?, Education Required, Technical Skills, Creative Skills, Soft Skills, Positives, Challenges, A Day in the Life.
# - Only assign weightage (%) to relevant skill-related or activity-based categories.
# - Leave weightage blank (—) for descriptive-only rows like "What is it?", "Positives", etc.
# - Use <br> to format line breaks inside table cells for better markdown formatting.
# - Make sure percentages add up to 100% where applicable.

# Output must be markdown-compatible.
#     """

#     response = client.chat.completions.create(
#         model="gpt-4o",
#         messages=[
#             {"role": "system", "content": "You are a helpful assistant that generates structured career matrices."},
#             {"role": "user", "content": prompt}
#         ],
#         temperature=0.7
#     )

#     return response.choices[0].message.content.strip()


# if __name__ == "__main__":
#     career = input("Enter a career name (e.g., Game Developer, Data Scientist, UI/UX Designer): ")
#     matrix = generate_career_matrix(career)
#     print("\nGenerated Career Matrix:\n")
#     print(matrix)


import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="Career Skill Matrix Generator", layout="wide")

# Title
st.title("Career Skill Matrix Generator")
st.write("Enter a career name and get a full skill breakdown.")

# Input
career = st.text_input("Enter a Career (e.g., Data Scientist, UI/UX Designer, AI Engineer)", "")

if st.button("Generate Career Matrix") and career:
    with st.spinner("Thinking..."):

        prompt = f"""
        You are a career coach. Create a comprehensive career matrix for the role: '{career}'.
        The matrix should include:
        1. What is it? (brief description of the career)
        2. Key Skills (with category: Technical, Soft, or Domain-specific)
        3. Learning Resources
        4. Tools/Technologies(Skills) commonly used
        5. Positives (if any)
        6. Challenges (if any)
        7. A Day in the Life (brief description)
        For each section, add **weightage in %** (sum = 100%) (if any). 
        Format it clearly using headings and bullet points.
        At the end of each section, list the **sources used** (official websites, UPSC, industry reports, etc.)
        """

        try:
            response = client.chat.completions.create(
                model="gpt-4",  # Or "gpt-3.5-turbo" if cheaper
                messages=[
                    {"role": "system", "content": "You are a career guide bot."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )

            content = response.choices[0].message.content
            st.markdown(content)

        except Exception as e:
            st.error(f"Error: {str(e)}")
else:
    st.info("Enter a career name and click the button.")

