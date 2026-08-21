import plotly.graph_objects as go
import streamlit as st


def risk_chart(score):

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            title={
                "text":"Risk Score"
            },
            gauge={
                "axis":{
                    "range":[0,10]
                }
            }
        )
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )



def sentiment_chart(score):

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            title={
                "text":"News Sentiment"
            },
            gauge={
                "axis":{
                    "range":[-1,1]
                }
            }
        )
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )