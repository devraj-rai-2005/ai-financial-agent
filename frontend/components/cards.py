import streamlit as st


def agent_card(title, icon, content, confidence=None):

    st.markdown(
        f"""
        <div style="
        border:1px solid #444;
        padding:20px;
        border-radius:15px;
        margin-bottom:15px;
        ">

        <h3>{icon} {title}</h3>

        <p>{content}</p>

        </div>
        """,
        unsafe_allow_html=True
    )


    if confidence:

        st.progress(confidence)

        st.caption(
            f"Confidence: {confidence*100:.0f}%"
        )