# import streamlit as st
# from openai import OpenAI
# import os
# from dotenv import load_dotenv

# # Load API key from .env
# load_dotenv()
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# st.set_page_config(page_title="Career Skill Matrix Generator", layout="wide")

# # Title
# st.title("Career Skill Matrix Generator")
# st.write("Enter a career name and get a full skill breakdown.")

# # Input
# career = st.text_input("Enter a Career (e.g., Data Scientist, UI/UX Designer, AI Engineer)", "")

# if st.button("Generate Career Matrix") and career:
#     with st.spinner("Thinking..."):

#         prompt = f"""
#         You are a career coach. Create a comprehensive career matrix for the role: '{career}'.
#         The matrix should include:
#         1. What is it? (brief description of the career)
#         2. Key Skills (with category: Technical, Soft, or Domain-specific)
#         3. Learning Resources
#         4. Tools/Technologies(Skills) commonly used
#         5. Positives (if any)
#         6. Challenges (if any)
#         7. A Day in the Life (brief description)
#         For each section, add **weightage in %** (sum = 100%) (if any) and tell me how you calculate this. 
#         Format it clearly using headings and bullet points.
#         At the end of each section, list the **sources used** (official websites, UPSC, industry reports, etc.)

#         """

#         try:
#             response = client.chat.completions.create(
#                 model="gpt-4",  # Or "gpt-3.5-turbo" if cheaper
#                 messages=[
#                     {"role": "system", "content": "You are a career guide bot."},
#                     {"role": "user", "content": prompt}
#                 ],
#                 temperature=0.7
#             )

#             content = response.choices[0].message.content
#             st.markdown(content)

#         except Exception as e:
#             st.error(f"Error: {str(e)}")
# else:
#     st.info("Enter a career name and click the button.")


# import streamlit as st
# from openai import OpenAI
# import os
# from dotenv import load_dotenv
# import requests
# from datetime import datetime

# # Load API keys
# load_dotenv()
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
# SERPER_API_KEY = os.getenv("SERPER_API_KEY")

# st.set_page_config(page_title="Career Skill Matrix Generator", layout="wide")

# st.title("Career Skill Matrix Generator")
# st.write("Enter a career name and get a skill breakdown based on the most popular real user experiences.")

# # -------- Search Function --------
# def search_user_experience(career_name):
#     """Search Google for user experiences related to the career."""
#     url = "https://google.serper.dev/search"
#     payload = {
#         "q": f"{career_name} career user experience OR 'day in the life' site:medium.com OR site:reddit.com OR site:quora.com OR site:youtube.com OR site:linkedin.com",
#         "num": 10
#     }
#     headers = {
#         "X-API-KEY": SERPER_API_KEY,
#         "Content-Type": "application/json"
#     }
#     try:
#         response = requests.post(url, json=payload, headers=headers)
#         data = response.json()
#         results = []
#         if "organic" in data:
#             for idx, item in enumerate(data["organic"], start=1):
#                 title = item.get("title", "")
#                 link = item.get("link", "")
#                 snippet = item.get("snippet", "")
#                 results.append({
#                     "title": title,
#                     "link": link,
#                     "snippet": snippet,
#                     "position": idx,
#                     "likes": 0,       # Placeholder
#                     "comments": 0,    # Placeholder
#                     "shares": 0,      # Placeholder
#                     "date_posted": datetime.now(),  # Placeholder
#                     "credibility": 5  # Neutral credibility baseline
#                 })
#         return results
#     except Exception as e:
#         return []

# # -------- Weighted Ranking Function --------
# def rank_experiences(experiences):
#     """Rank experiences using weighted scoring for popularity, engagement, recency, and credibility."""

#     if not experiences:
#         return []

#     max_likes = max((exp.get('likes', 0) for exp in experiences), default=1)
#     max_comments = max((exp.get('comments', 0) for exp in experiences), default=1)
#     max_shares = max((exp.get('shares', 0) for exp in experiences), default=1)
#     max_days_old = max(((datetime.now() - exp.get('date_posted', datetime.now())).days for exp in experiences), default=1)

#     for exp in experiences:
#         days_old = (datetime.now() - exp.get('date_posted', datetime.now())).days

#         popularity_score = (exp.get('likes', 0) / max_likes) * 30 if max_likes else 0
#         engagement_score = (exp.get('comments', 0) / max_comments) * 25 if max_comments else 0
#         shareability_score = (exp.get('shares', 0) / max_shares) * 20 if max_shares else 0
#         recency_score = (1 - (days_old / max_days_old)) * 15 if max_days_old else 0
#         credibility_score = (exp.get('credibility', 5) / 10) * 10

#         exp["score"] = round(popularity_score + engagement_score + shareability_score + recency_score + credibility_score, 2)

#     return sorted(experiences, key=lambda x: x["score"], reverse=True)

# # -------- GPT Matrix Generator --------
# def generate_matrix_from_experience(exp, career):
#     """Generate a career matrix from one specific user experience."""
#     prompt = f"""
#     You are a career coach. Based on the following real-world user experience about '{career}':
#     Title: {exp['title']}
#     Snippet: {exp['snippet']}
#     Link: {exp['link']}

#     Create a comprehensive career matrix for the role: '{career}'.
#     Include:
#     1. What is it?
#     2. Key Skills (Technical, Soft, Domain-specific)
#     3. Learning Resources
#     4. Tools/Technologies
#     5. Positives
#     6. Challenges
#     7. A Day in the Life
#     Add **weightage in %** for each section (sum = 100%), and explain calculation.
#     Format clearly with headings & bullet points.
#     """

#     try:
#         response = client.chat.completions.create(
#             model="gpt-4",
#             messages=[
#                 {"role": "system", "content": "You are a career guide bot."},
#                 {"role": "user", "content": prompt}
#             ],
#             temperature=0.7
#         )
#         return response.choices[0].message.content
#     except Exception as e:
#         return f"Error generating matrix: {str(e)}"

# # -------- Main Logic --------
# career = st.text_input("Enter a Career (e.g., Data Scientist, UI/UX Designer, AI Engineer)", "")

# if st.button("Generate Career Matrix") and career:
#     with st.spinner("Searching for user experiences..."):
#         experiences = search_user_experience(career)

#     if experiences:
#         ranked_experiences = rank_experiences(experiences)
#         st.success(f"Found {len(ranked_experiences)} experiences. Showing top 1 based on ranking...")

#         # -------- NEW SECTION: Show All Experiences with Scores --------
#         st.subheader("🔍 All Retrieved User Experiences with Scores")
#         for idx, exp in enumerate(ranked_experiences, start=1):
#             st.markdown(f"**{idx}. {exp['title']}**")
#             st.markdown(f"- **Score**: {exp['score']}")
#             st.markdown(f"- **Snippet**: {exp['snippet']}")
#             st.markdown(f"- [Link to Article]({exp['link']})")
#             st.markdown("---")

#         # -------- Generate Matrix from Top Experience --------
#         for idx, exp in enumerate(ranked_experiences[:1], start=1):
#             st.markdown(f"## Matrix {idx}: {exp['title']}")
#             st.caption(f"Source: {exp['link']} | Score: {exp['score']}")
#             with st.spinner(f"Generating matrix {idx}..."):
#                 matrix = generate_matrix_from_experience(exp, career)
#             st.markdown(matrix)

#     else:
#         st.warning("No user experiences found. Using default knowledge.")

#         default_prompt = f"""
#         You are a career coach. Create a comprehensive career matrix for the role: '{career}'.
#         The matrix should include:
#         1. What is it?
#         2. Key Skills (Technical, Soft, Domain-specific)
#         3. Learning Resources
#         4. Tools/Technologies
#         5. Positives
#         6. Challenges
#         7. A Day in the Life
#         Add **weightage in %** for each section (sum = 100%), and explain calculation.
#         Format clearly with headings & bullet points.
#         """

#         try:
#             with st.spinner("Generating default matrix..."):
#                 response = client.chat.completions.create(
#                     model="gpt-4",
#                     messages=[
#                         {"role": "system", "content": "You are a career guide bot."},
#                         {"role": "user", "content": default_prompt}
#                     ],
#                     temperature=0.7
#                 )
#                 st.markdown(response.choices[0].message.content)
#         except Exception as e:
#             st.error(f"Error: {str(e)}")
# else:
#     st.info("Enter a career name and click the button.")




import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv
import requests
from datetime import datetime

# Load API keys
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
SERPER_API_KEY = os.getenv("SERPER_API_KEY")

st.set_page_config(page_title="Career Skill Matrix Generator", layout="wide")

st.title("Career Skill Matrix Generator")
st.write("Enter a career name and get a skill breakdown based on the most popular real user experiences.")

# -------- GPT-Based Credibility Scoring --------
def get_credibility_score(exp, career):
    """Use GPT to evaluate the credibility of an article as a real career experience."""
    prompt = f"""
Evaluate the credibility of the following article as a source of real-world career experience for the role: '{career}'.

Title: {exp['title']}
Snippet: {exp['snippet']}
Link: {exp['link']}

On a scale of 1 to 10, rate the **credibility** of this article, considering:
- How detailed and personal the experience sounds
- Whether the source/platform is trustworthy for professional experiences (e.g., Medium > Reddit > random blogs)
- Relevance to the actual career
- Whether it appears written by someone who **has done the job**

Respond ONLY with a single number from 1 to 10. No explanation.
"""
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a career evaluation assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )
        score_text = response.choices[0].message.content.strip()
        score = float(score_text)
        return max(1, min(10, round(score)))
    except Exception as e:
        print(f"Error getting credibility score: {e}")
        return 5  # fallback default


# -------- Search Function --------
def search_user_experience(career_name):
    """Search Google for user experiences related to the career."""
    url = "https://google.serper.dev/search"
    payload = {
        "q": f"{career_name} career user experience OR 'day in the life' site:medium.com OR site:reddit.com OR site:quora.com OR site:youtube.com OR site:linkedin.com",
        "num": 5
    }
    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }
    try:
        response = requests.post(url, json=payload, headers=headers)
        data = response.json()
        results = []
        if "organic" in data:
            for idx, item in enumerate(data["organic"], start=1):
                title = item.get("title", "")
                link = item.get("link", "")
                snippet = item.get("snippet", "")

                exp = {
                    "title": title,
                    "link": link,
                    "snippet": snippet,
                    "position": idx
                }

                # Add dynamic credibility score via GPT
                exp["credibility"] = get_credibility_score(exp, career_name)

                results.append(exp)
        return results
    except Exception as e:
        st.error(f"Search failed: {e}")
        return []


# -------- Ranking Function Using Google Position & GPT Credibility --------
def rank_experiences(experiences):
    """Rank using Google search result position and GPT-generated credibility score."""
    if not experiences:
        return []

    max_position = max((exp.get("position", 10) for exp in experiences), default=10)

    for exp in experiences:
        # Google Rank Score (higher for top positions)
        rank_score = ((max_position - exp.get("position", 10)) / (max_position - 1)) * 80  # out of 80

        # GPT Credibility Score (1–10 scaled to 0–20)
        credibility_score = (exp.get("credibility", 5) / 10) * 20

        exp["score"] = round(rank_score + credibility_score, 2)

    return sorted(experiences, key=lambda x: x["score"], reverse=True)


# -------- GPT Matrix Generator --------
def generate_matrix_from_experience(exp, career):
    """Generate a career matrix from one specific user experience."""
    prompt = f"""
You are a career coach. Based on the following real-world user experience about '{career}':
Title: {exp['title']}
Snippet: {exp['snippet']}
Link: {exp['link']}

Create a comprehensive career matrix for the role: '{career}'.
Include:
1. What is it?
2. Key Skills (Technical, Soft, Domain-specific)
3. Learning Resources
4. Tools/Technologies
5. Positives
6. Challenges
7. A Day in the Life
Add **weightage in %** for each section (sum = 100%), and explain calculation.
Format clearly with headings & bullet points.
after bullet point write an description where write what is mean of bullet point , why is neccessary and how to achieve it.
"""
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a career guide bot."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating matrix: {str(e)}"


# -------- Main App Logic --------
career = st.text_input("Enter a Career (e.g., Data Scientist, UI/UX Designer, AI Engineer)", "")

if st.button("Generate Career Matrix") and career:
    with st.spinner("🔎 Searching for user experiences..."):
        experiences = search_user_experience(career)

    if experiences:
        ranked_experiences = rank_experiences(experiences)
        st.success(f"Found {len(ranked_experiences)} experiences. Showing top one based on ranking...")

        # Show All Articles with Scores
        st.subheader("📰 All Retrieved Articles with Credibility & Rank Score")
        for idx, exp in enumerate(ranked_experiences, start=1):
            st.markdown(f"**{idx}. {exp['title']}**")
            st.markdown(f"- **Credibility (1-10)**: {exp['credibility']}")
            st.markdown(f"- **Rank Score**: {exp['score']}")
            st.markdown(f"- **Snippet**: {exp['snippet']}")
            st.markdown(f"- [🔗 Link to Article]({exp['link']})")
            st.markdown("---")

        # Generate Career Matrix for Top Article
        top_exp = ranked_experiences[0]
        st.markdown(f"## 🧠 Career Matrix: {top_exp['title']}")
        st.caption(f"Source: {top_exp['link']} | Score: {top_exp['score']}")

        with st.spinner("🧩 Generating skill matrix..."):
            matrix = generate_matrix_from_experience(top_exp, career)
        st.markdown(matrix)

    else:
        st.warning("No user experiences found. Using default knowledge.")

        default_prompt = f"""
You are a career coach. Create a comprehensive career matrix for the role: '{career}'.
The matrix should include:
1. What is it?
2. Key Skills (Technical, Soft, Domain-specific)
3. Learning Resources
4. Tools/Technologies
5. Positives
6. Challenges
7. A Day in the Life
Add **weightage in %** for each section (sum = 100%), and explain calculation.
Format clearly with headings & bullet points.
after bullet point write an description where write what is mean of bullet point , why is neccessary and how to achieve it.
"""
        try:
            with st.spinner("Generating default matrix..."):
                response = client.chat.completions.create(
                    model="gpt-4",
                    messages=[
                        {"role": "system", "content": "You are a career guide bot."},
                        {"role": "user", "content": default_prompt}
                    ],
                    temperature=0.7
                )
                st.markdown(response.choices[0].message.content)
        except Exception as e:
            st.error(f"Error: {str(e)}")
else:
    st.info("Enter a career name and click the button.")
