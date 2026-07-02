import streamlit as st
from graph import build_graph

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="📧 Multi-Agent Email System",
    page_icon="📨",
    layout="wide"
)

# ----------------------------
# Custom CSS
# ----------------------------
st.markdown("""
<style>

.main{
    background:#0f172a;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

.title{
    font-size:45px;
    font-weight:700;
    text-align:center;
    color:white;
}

.subtitle{
    text-align:center;
    color:#cbd5e1;
    font-size:18px;
    margin-bottom:30px;
}

.box{
    background:#1e293b;
    padding:25px;
    border-radius:15px;
    border:1px solid #334155;
}

.success-box{
    background:#052e16;
    border:1px solid #22c55e;
    border-radius:15px;
    padding:20px;
    color:white;
}

.code-box{
    background:#0f172a;
    border-radius:12px;
    padding:20px;
    border:1px solid #334155;
    color:white;
}

.stButton>button{
    width:100%;
    height:55px;
    border-radius:10px;
    font-size:18px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# Header
# ----------------------------

st.markdown(
    '<div class="title">📧 Multi-Agent Email System</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">Composer Agent ➜ Sender Agent (LangGraph Workflow)</div>',
    unsafe_allow_html=True,
)

left, right = st.columns([1,1])

# ----------------------------
# Left Panel
# ----------------------------

with left:

    st.markdown('<div class="box">', unsafe_allow_html=True)

    topic = st.text_input(
        "📌 Email Topic",
        placeholder="Example: Internship Follow-up"
    )

    context = st.text_area(
        "📝 Extra Context",
        height=180,
        placeholder="Any extra instructions..."
    )

    recipient = st.text_input(
        "📨 Recipient Email",
        placeholder="someone@example.com"
    )

    send = st.button("🚀 Generate & Send Email")

    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------
# Right Panel
# ----------------------------

with right:

    st.markdown('<div class="box">', unsafe_allow_html=True)

    st.subheader("Agent Status")

    if send:

        if not topic:
            st.error("Please enter a topic.")
            st.stop()

        if not recipient:
            st.error("Please enter recipient email.")
            st.stop()

        with st.spinner("🤖 Composer Agent is writing the email..."):

            app = build_graph()

            final_state = app.invoke(
                {
                    "topic": topic,
                    "context": context,
                    "recipient": recipient,
                }
            )

        st.success("✅ Workflow Finished")

        st.markdown("---")

        st.subheader("📌 Subject")

        st.markdown(
            f"""
<div class="code-box">
{final_state["subject"]}
</div>
""",
            unsafe_allow_html=True,
        )

        st.subheader("📄 Email Body")

        st.markdown(
            f"""
<div class="code-box">
<pre style="white-space:pre-wrap;color:white;">
{final_state["body"]}
</pre>
</div>
""",
            unsafe_allow_html=True,
        )

        st.subheader("📤 Sender Result")

        st.markdown(
            f"""
<div class="success-box">
<b>{final_state["send_result"]}</b>
</div>
""",
            unsafe_allow_html=True,
        )

    else:

        st.info(
            """
Fill the form on the left and press **Generate & Send Email**.
The workflow will:

1. Composer Agent generates the email.
2. Sender Agent sends it.
3. The generated email and delivery status appear here.
"""
        )

    st.markdown("</div>", unsafe_allow_html=True)