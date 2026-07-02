import uuid

import requests
import streamlit as st

BACKEND_URL = "http://127.0.0.1:8000/chat"
HEALTH_URL = "http://127.0.0.1:8000/health"

st.set_page_config(
    page_title="LangChain Tool Calling Agent",
    page_icon="🤖",
    layout="wide",
)

# --------------------------------------------------
# Session State
# --------------------------------------------------

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.title("🤖 LangChain Agent")

    st.write("### Backend Status")

    try:
        health = requests.get(HEALTH_URL, timeout=5)

        if health.status_code == 200:
            st.success("🟢 Connected")
        else:
            st.error("🔴 Backend Error")

    except Exception:
        st.error("🔴 Backend Offline")

    st.divider()

    st.write("### Conversation")

    st.code(st.session_state.thread_id)

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.thread_id = str(uuid.uuid4())
        st.rerun()

    st.divider()

    st.markdown(
        """
### Available Tools

🌦 Weather Tool

🔍 Web Search Tool
"""
    )

# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("🤖 LangChain Tool Calling Agent")

st.caption(
    "Agent capable of fetching weather data"
)

# --------------------------------------------------
# Display Chat History
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --------------------------------------------------
# Chat Input
# --------------------------------------------------

prompt = st.chat_input("Ask me anything...")

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        status = st.status(
            "🤔 Thinking...",
            expanded=False,
        )

        try:

            response = requests.post(
                BACKEND_URL,
                json={
                    "thread_id": st.session_state.thread_id,
                    "message": prompt,
                },
                timeout=120,
            )

            if response.status_code == 200:

                answer = response.json().get(
                    "response",
                    "No response received."
                )

                status.update(
                    label="✅ Completed",
                    state="complete",
                )

            else:

                answer = f"""
⚠️ Backend returned an error.

Status Code: {response.status_code}

Please check the backend logs for more details.
"""

                status.update(
                    label="❌ Backend Error",
                    state="error",
                )

        except requests.ConnectionError:

            answer = """
❌ Unable to connect to the FastAPI backend.

Possible reasons:

- Backend is not running
- Wrong backend URL
- Network issue

Start the backend using:

uvicorn backend.main:app --reload
"""

            status.update(
                label="❌ Connection Failed",
                state="error",
            )

        except requests.Timeout:

            answer = """
⏳ The request timed out.

The model is taking longer than expected.

Please try again.
"""

            status.update(
                label="⏳ Request Timed Out",
                state="error",
            )

        except requests.RequestException as e:

            answer = f"""
⚠️ Request Failed

{str(e)}
"""

            status.update(
                label="❌ Request Failed",
                state="error",
            )

        except Exception as e:

            answer = f"""
⚠️ Unexpected Error

{str(e)}
"""

            status.update(
                label="❌ Unexpected Error",
                state="error",
            )

        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )