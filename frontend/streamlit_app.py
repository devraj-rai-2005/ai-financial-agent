import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(
    page_title="AI Financial Intelligence",
    page_icon="📈",
    layout="wide"
)

st.title("🚀 AI Financial Intelligence Platform")

st.caption(
    "Powered by LangGraph • Multi-Agent AI • Technical Analysis • News Intelligence"
)


symbol = st.text_input(
    "Enter Stock Symbol",
    "AAPL"
)

symbol = symbol.upper().strip()

if not symbol:
    st.warning("Enter a stock symbol.")
    st.stop()

if st.button("Analyze"):

    with st.spinner("Running Multi-Agent Financial Analysis..."):
        
        
        try:
            res = requests.get(
            f"http://127.0.0.1:8000/analyze/{symbol}",
            timeout=120)
            
            
        except requests.exceptions.RequestException as e:
            st.error(f"Unable to connect to backend.\n\n{e}")
            st.stop()
        
        if res.status_code != 200:
            st.error("Backend Error")   
            st.stop()

        response = res.json()

        if "result" not in response:
            st.error(response)
            st.stop()

        data = response["result"]
        
    
    market = data["market"]["data"]
    currency = market.get("currency", "USD")

    currency_symbol = {
        "INR": "₹",
        "USD": "$",
        "EUR": "€",
        "GBP": "£",
        "JPY": "¥",
    }.get(currency, currency)
    
    score = data["investment_score"]
    technical = data["technical"]["data"]

    dates = market["dates"]
    prices = market["history"]
    volume = market["volume"]

    # ------------------------
    # Metrics
    # ------------------------

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Current Price",
        f"{currency_symbol}{market['current_price']:,.2f}"
    )

    c2.metric(
        "PE Ratio",
        round(market["pe_ratio"] ,2)
    )

    c3.metric(
        "Beta",
        round(market["beta"],2)
    )

    c4.metric(
        "Volatility",
        f"{round(market['volatility'],2)}%"
    )

    st.divider()
    
    # ------------------------
    # Investment Score
    # ------------------------

    st.subheader("⭐ Investment Score")

    st.progress(min(max(score/100,0),1))

    st.metric(
        "Overall Score",
        f"{score}/100"
    )
    
    # ------------------------
    # Price Chart
    # ------------------------

    st.subheader("📈 Price History")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=dates,
            y=prices,
            mode="lines",
            name="Close Price",
            line=dict(width=3)
        )
    )

    fig.add_trace(
        go.Scatter(
            x=dates,
            y=pd.Series(prices).rolling(20).mean(),
            mode="lines",
            name="MA20"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=dates,
            y=pd.Series(prices).rolling(50).mean(),
            mode="lines",
            name="MA50"
        )
    )

    fig.update_layout(
        title="Price History",
        height=500,
        hovermode="x unified",
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)
    

    # ------------------------
    # Volume
    # ------------------------

    st.subheader("📊 Volume")

    volume_fig = go.Figure()

    volume_fig.add_trace(
        go.Bar(
            x=dates,
            y=volume,
            name="Volume" ,
            
        )
    )
    
    volume_fig.update_layout(template="plotly_white")

    st.plotly_chart(
        volume_fig,
        width=True
    )

    # ------------------------
    # Technical
    # ------------------------

    st.subheader("📉 Technical Indicators")

    a, b, c, d = st.columns(4)

    a.metric("RSI", technical["rsi"])

    b.metric("MACD", technical["macd_signal"])

    c.metric("Trend", technical["trend"])

    d.metric(
        "Bollinger",
        technical["bollinger_signal"]
    )

    st.divider()
    
    st.subheader("🟢 RSI Gauge")

    rsi = technical["rsi"]

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=rsi,
        title={"text":"RSI"},
        gauge={
            "axis":{"range":[0,100]},
            "steps":[
                {"range":[0,30]},
                {"range":[30,70]},
                {"range":[70,100]},
            ]
        }
    ))
    
    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, width='content' , use_container_width=False)
    
    st.subheader("📉 MACD")

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=["MACD"],
            y=[technical["macd"]]
        )
    )

    fig.add_trace(
        go.Bar(
            x=["Signal"],
            y=[technical["signal"]]
        )
    )
    
    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)
    
    news = data["news"]
    score = news["sentiment"]["score"]

    st.subheader("📰 News Sentiment")

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={"text":"Sentiment"},
        gauge={
            "axis":{"range":[-1,1]}
        }
    ))
    
    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)
    
    risk = data["risk"]

    st.subheader("🛡 Risk Meter")

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk["score"],
        title={"text":risk["level"]},
        gauge={
            "axis":{"range":[0,10]}
        }
    ))
    
    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)

    # ------------------------
    # AI Committee
    # ------------------------

    st.header("🐂 Investment Committee")

    bull, bear = st.columns(2)

    with bull:
        st.success("Bull Thesis")
        st.markdown(data["bull"])

    with bear:
        st.error("Bear Thesis")
        st.markdown(data["bear"])

    st.divider()

    st.warning("⚖ Judge")
    st.markdown(data["judge"])

    st.divider()

    st.info("🧠 Reflection")
    st.markdown(data["reflection"])

    st.divider()

    st.success("📄 Final Report")
    st.markdown(data["report"])
    
    st.download_button(
        "📥 Download Report",
        data["report"],
        file_name=f"{symbol}_analysis.md",
        mime="text/markdown"
    )
    

    # --------------------------------------------------------
    # PHASE 4.1 — BATCH 4 (Professional Timeline UI Deployment)
    # --------------------------------------------------------
    st.divider()
    st.header("🤖 AI Agent Execution Timeline")

    # Step 3: Get timeline data safely
    timeline = data.get("timeline", [])

    if timeline:
        # Step 6 & 7: Calculate totals and stats
        total_time = sum(float(step["duration"]) for step in timeline)
        st.metric("⏱ Total Workflow Time",f"{total_time:.2f} sec")
        completed = sum(1 for s in timeline if s["status"] == "Completed")
        failed = sum(1 for s in timeline if s["status"] == "Failed")
        
        # Step 9: Progress Bar
        progress = completed / len(timeline)
        st.progress(progress)

        # High-level metrics layout
        m_col1, m_col2, m_col3, m_col4 = st.columns(4)
        m_col1.metric("⏱ Total Workflow Time", f"{total_time:.2f} sec")
        m_col2.metric("Agents Executed", len(timeline))
        m_col3.metric("Completed", completed)
        m_col4.metric("Failed", failed)

        # Step 4 & 5: Create and show the Summary DataFrame
        rows = []
        for step in timeline:
            rows.append({
                "Agent": step["agent"],
                "Status": step["status"],
                "Duration (sec)": float(step["duration"]) , 
                "Summary": step["summary"],
            })
        
        timeline_df = pd.DataFrame(rows)
        
        st.subheader("📊 Performance Overview")
        st.dataframe(
            timeline_df,
            use_container_width=True,
            hide_index=True,
        )

        # Step 8: Detailed Expandable Log entries
        st.subheader("📜 Execution Log")
        for step in timeline:
            with st.expander(f"🤖 {step['agent']} ({step['duration']} sec)"):
                st.write(f"**Status:** {step['status']}")
                st.write(step["summary"])
    else:
        st.info("No execution timeline data available for this analysis pipeline.")




        

st.divider()

st.caption(
    "AI Financial Intelligence Platform | Built with LangGraph, FastAPI, Streamlit and Gemini"
)