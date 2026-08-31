import streamlit as st
import pandas as pd
import re

st.set_page_config(page_title="FocusPilot", layout="wide")
st.title("FocusPilot — AI Productivity Assistant Prototype")
st.caption("Local rule-based demo. No external API key required.")

st.subheader("Paste your notes/tasks")
text = st.text_area(
    "Example",
    "Finish Q3 pricing analysis by Friday.\n"
    "Email recruiter about interview availability tomorrow.\n"
    "Prepare dashboard for Monday review.\n"
    "Read paper on recommender systems sometime this month."
)

def extract_items(txt):
    lines = [x.strip(" -•\t") for x in txt.splitlines() if x.strip()]
    rows = []
    for line in lines:
        low = line.lower()
        if "tomorrow" in low:
            urgency = 5
        elif "friday" in low or "monday" in low:
            urgency = 4
        elif "month" in low or "sometime" in low:
            urgency = 2
        else:
            urgency = 3
        impact = 5 if any(k in low for k in ["recruiter","pricing","dashboard","client","interview"]) else 3
        score = urgency * impact
        rows.append({"task": line, "urgency": urgency, "impact": impact, "priority_score": score})
    return pd.DataFrame(rows).sort_values(["priority_score","urgency"], ascending=False)

if st.button("Generate plan"):
    tasks = extract_items(text)
    st.subheader("Prioritized work")
    st.dataframe(tasks, use_container_width=True)
    st.subheader("Today's focus")
    for t in tasks.head(3)["task"]:
        st.write("•", t)

    st.subheader("Meeting follow-up draft")
    st.text_area("Draft", "Thanks for the discussion. Key next steps:\n" + "\n".join(f"- {x}" for x in tasks.head(3)["task"]), height=160)
