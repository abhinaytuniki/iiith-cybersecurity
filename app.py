import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu
st.set_page_config(
    page_title="Cybersecurity Programme Discovery",
    layout="wide"
)

# ---------------------------
# -----------------------------
# TOP NAVIGATION
# -----------------------------

st.title("IIIT Hyderabad | Programme Discovery")

page = option_menu(
    menu_title=None,
    options=[
        "Overview",
        "Market Opportunity",
        "Target Audience",
        "Competitor Analysis",
        "Proposed Programme",
        "Learning Modules",
        "Revenue Simulation",
        "Launch Roadmap",
        "Sources & Assumptions"
    ],
    icons=[
        "house",
        "graph-up-arrow",
        "people",
        "bar-chart",
        "lightbulb",
        "book",
        "calculator",
        "signpost",
        "journal-text"
    ],
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {
            "padding": "5px",
            "background-color": "#f8f9fa"
        },
        "icon": {
            "color": "#1E3A5F",
            "font-size": "14px"
        },
        "nav-link": {
            "font-size": "14px",
            "text-align": "center",
            "margin": "2px",
            "--hover-color": "#e6edf5"
        },
        "nav-link-selected": {
            "background-color": "#1E3A5F",
            "color": "white"
        }
    }
)

st.divider()

st.divider()

st.sidebar.caption("IIIT Hyderabad")
st.sidebar.caption("Cybersecurity Programme Discovery")
st.sidebar.caption("Strategic Business Case")

# ---------------------------
# OVERVIEW
# ---------------------------

if page == "Overview":

    st.title("AI-Powered Cyber Defence & Security Operations")

    st.caption(
        "Proposed Executive Education Programme"
    )

    st.info("Status: Market Validation Required")

    col1, col2, col3 = st.columns(3)

    col1.metric("Duration", "4 Months")
    col2.metric("Indicative Fee", "₹1.20 Lakh")
    col3.metric("Proposed Pilot Cohort", "40")
    st.divider()

    st.subheader("Strategic Opportunity")

    st.write("""
    Organisations are increasingly exploring artificial
    intelligence to strengthen cybersecurity operations.

    At the same time, AI adoption introduces new security
    challenges, including risks associated with generative
    AI, large language models and AI-enabled systems.

    This creates a potential opportunity for an executive
    programme combining cybersecurity, artificial intelligence
    and practical security operations.
    """)

    st.subheader("Proposed Value Proposition")

    st.markdown("""
    - AI-powered threat detection
    - Intelligent security operations
    - Securing Generative AI and LLM applications
    - AI-assisted incident response
    - Hands-on cybersecurity projects
    """)

    st.subheader("Executive Recommendation")

    st.success("""
    Proceed with structured market validation before
    committing to a full programme launch.
    """)

# ---------------------------
# MARKET OPPORTUNITY
# ---------------------------

elif page == "Market Opportunity":

    st.title("Market Opportunity")

    st.subheader("Why this opportunity matters")

    st.markdown("""
    ### 1. AI-enabled cybersecurity

    Explore how AI is transforming threat detection,
    security analytics and incident response.

    ### 2. Emerging AI security risks

    Evaluate enterprise requirements for securing
    generative AI, LLMs and AI applications.

    ### 3. Workforce capability gap

    Investigate whether cybersecurity professionals
    require structured upskilling in AI-enabled security.

    ### 4. Enterprise training opportunity

    Validate demand from BFSI, GCCs, technology
    companies and cybersecurity service providers.
    """)

    st.subheader("Industry Demand Indicators")

    st.caption(
        "Source: DSCI–SANS, Indian Cyber Security "
        "Skilling Landscape 2025–2026"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Critical AI Security Skills",
        "83%"
    )

    col2.metric(
        "Demand for AI Security Engineers",
        "78%"
    )

    col3.metric(
        "Limited Talent Availability",
        "73%"
    )

    col4, col5 = st.columns(2)

    col4.metric(
        "Practical Skills Gap",
        "63%"
    )

    col5.metric(
        "Active AI/GenAI Projects",
        "62%"
    )

    st.subheader("Strategic Implication")

    st.write(
        "The findings indicate a growing need for "
        "specialised cybersecurity capabilities as "
        "enterprises integrate AI into their "
        "technology environments."
    )

    st.write(
        "An executive programme combining AI-enabled "
        "cyber defence, practical security operations "
        "and AI system security could address this "
        "emerging capability gap."
    )

# ---------------------------
# TARGET AUDIENCE
# ---------------------------

elif page == "Target Audience":

    st.title("Target Audience")
    audience = pd.DataFrame({
        "Segment": [
            "SOC Analysts and Team Leads",
            "Cybersecurity Managers",
            "Cloud Security Professionals",
            "Information Security Managers",
            "Technology Risk Professionals"
        ],
        "Experience": [
            "3–7 years",
            "5–12 years",
            "3–10 years",
            "5–12 years",
            "5–12 years"
        ],
        "Priority": [
            "Primary",
            "Primary",
            "Secondary",
            "Secondary",
            "Secondary"
        ],
        "Learning Need": [
            "AI-enabled threat detection and incident response",
            "AI-powered security operations and team capability",
            "Security of AI-enabled cloud applications",
            "Enterprise AI security strategy",
            "Emerging AI security risks and controls"
        ]
    })

    st.dataframe(
        audience,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Priority Enterprise Segments")

    st.markdown("""
    - Banking, Financial Services and Insurance
    - Global Capability Centres
    - IT and technology services
    - Cybersecurity consulting firms
    - Large enterprise security teams
    """)
    st.subheader("Buyer and Learner Personas")

    st.markdown("""
    **Learner**
    - Cybersecurity and SOC professionals
    - Mid-career technology professionals
    - Professionals transitioning into AI security

    **Decision Maker**
    - Chief Information Security Officer (CISO)
    - Head of Cybersecurity
    - Head of Learning and Development
    - Business Unit Head
    """)

    st.caption(
        "Audience segments are proposed hypotheses "
        "and require customer validation."
    )

# ---------------------------
# COMPETITOR ANALYSIS
# ---------------------------

elif page == "Competitor Analysis":

    st.title("Competitor Analysis")

    st.write(
        "Benchmarking AI and cybersecurity "
        "executive programmes in India."
    )

    # Competitor benchmarking

    st.subheader("Competitor Landscape")

    competitor_data = pd.DataFrame({
        "Institution": [
            "IIT Delhi",
            "IIT Hyderabad",
            "IIT Kharagpur",
            "IIIT Hyderabad (Proposed)"
        ],
        "Programme": [
            "Cybersecurity and AI",
            "Cybersecurity x GenAI",
            "AI-Enabled Cybersecurity",
            "AI-Powered Cyber Defence"
        ],
        "Duration": [
            "6 months",
            "4 months / 7 weekends*",
            "8 months",
            "4 months (Proposed)"
        ],
        "Fee (INR)": [
            140000,
            125000,
            140000,
            120000
        ],
        "Fee Status": [
            "Published",
            "Published",
            "Published",
            "Assumption"
        ]
    })

    st.dataframe(
        competitor_data,
        use_container_width=True,
        hide_index=True
    )
    st.subheader("Proposed Competitive Differentiation")

    st.markdown("""
    The proposed programme aims to differentiate
    itself through:

    - AI-powered security operations (SOC)
    - Practical threat detection and incident response
    - Security of GenAI, LLMs and AI applications
    - Enterprise-focused hands-on capstone projects

    **Positioning hypothesis:**

    A practice-oriented executive programme designed
    to help cybersecurity professionals use AI to
    defend enterprises and secure AI-enabled systems.
    """)
    st.caption(
        "Published fees exclude GST. "
        "The IIIT Hyderabad fee and duration "
        "are proposed assumptions."
    )

    st.warning(
        "IIT Hyderabad lists four months in its "
        "programme overview but seven weekends "
        "in its published schedule and brochure."
    )

    # Fee comparison

    st.subheader("Programme Fee Comparison")

    fig = px.bar(
        competitor_data,
        x="Institution",
        y="Fee (INR)",
        color="Fee Status",
        text="Fee (INR)",
        title="Published Fees vs Proposed Fee",
        labels={"Fee (INR)": "Programme Fee (₹)"}
    )

    fig.update_traces(
        texttemplate="₹%{text:,.0f}",
        textposition="outside"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Positioning

    st.subheader("Competitor Positioning")

    st.markdown("""
    - **IIT Delhi:** Cybersecurity, AI security,
      agentic attack surfaces and regulatory depth.
    - **IIT Hyderabad:** AI-powered cybersecurity,
      threat detection and adversarial AI.
    - **IIT Kharagpur:** AI-enabled cybersecurity,
      hands-on tools and practical projects.
    """)

    # Strategic hypothesis

    st.subheader("Potential Differentiation")

    st.info(
        "Explore enterprise-focused AI-powered "
        "security operations rather than another "
        "general cybersecurity programme."
    )

    st.markdown("""
    Potential focus areas:

    - AI-assisted Security Operations Centre (SOC)
    - Threat detection and alert prioritisation
    - Security automation and orchestration
    - Incident response simulations
    - Securing enterprise GenAI applications
    - Enterprise-sponsored capstone projects
    """)

    # Internal portfolio overlap

    st.subheader("Internal Portfolio Check")

    st.warning(
        "IIIT Hyderabad and ISAC announced an "
        "MoU in December 2026. Their first joint "
        "programme in AI & Cyber Security Product "
        "Management is tentatively planned for "
        "February 2027."
    )

    st.write(
        "Validate curriculum overlap and faculty "
        "availability before recommending a "
        "separate programme."
    )
    # Competitor Analysis
    
    st.subheader("Competitor Benchmarking")
    
    competitors = pd.DataFrame({
        "Institution": [
            "IIT Delhi",
            "IIT Hyderabad",
            "IIT Kharagpur"
        ],
        "Programme": [
            "Cybersecurity and AI",
            "Cybersecurity x GenAI",
            "AI-Enabled Cybersecurity"
        ],
        "Duration": [
            "6 Months",
            "4 Months",
            "8 Months"
        ],
        "Indicative Fee": [
            "₹1.40 Lakh",
            "₹1.25 Lakh",
            "₹1.40 Lakh"
        ]
    })
    
    st.dataframe(
        competitors,
        hide_index=True,
        use_container_width=True
    )
    
    # Sources
    
    st.subheader("Sources and References")
    
    st.markdown("""
    1. [IIT Delhi – Cybersecurity and AI](https://cepqip.iitd.ac.in/post/program/certificate-programme-in-cybersecurity-and-ai)
    
    2. [IIT Hyderabad – Cybersecurity x GenAI](https://aicybercourse.ai.iith.ac.in/)
    
    3. [IIT Kharagpur – AI-Enabled Cybersecurity](https://www.futurense.com/iit-kharagpur/pg-certificate-in-ai-enabled-cybersecurity)
    
    4. [IIIT Hyderabad – ISAC Partnership](https://www.isacfoundation.org/blog-iiit-hyderabad-isac-mou-ai-cyber-security-talent)
    """)

# ---------------------------
# PROPOSED PROGRAMME
# ---------------------------

elif page == "Proposed Programme":

    st.title("Proposed Programme")

    st.subheader(
        "Executive Programme in AI-Powered "
        "Cyber Defence & Security Operations"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        **Programme Duration**

        4 months

        **Indicative Programme Fee**

        ₹1,20,000 per participant

        **Proposed Target Experience**

        3–12 years
        """)

    with col2:

        st.markdown("""
        **Proposed Format**

        Weekend / blended learning

        **Proposed Pedagogy**

        Concepts, labs, case studies and capstone

        **Primary Audience**

        Cybersecurity and technology professionals
        """)

    st.subheader("Programme Differentiation")

    st.markdown("""
    - Combination of AI and cybersecurity
    - Practical security operations orientation
    - Focus on emerging AI security risks
    - Enterprise-oriented use cases
    - Applied capstone project
    """)

    st.caption(
        "All programme specifications are proposed "
        "and subject to institutional approval."
    )

# ---------------------------
# LEARNING MODULES
# ---------------------------

elif page == "Learning Modules":

    st.title("Proposed Curriculum")

    modules = [
        {
            "month": "Month 1",
            "title": "Enterprise Cybersecurity Foundations",
            "topics": """
            - Cybersecurity architecture
            - Threat landscape
            - Security operations fundamentals
            - Risk management and governance
            """
        },
        {
            "month": "Month 2",
            "title": "AI-Powered Threat Detection",
            "topics": """
            - Machine learning for cybersecurity
            - Anomaly detection
            - Security analytics
            - AI-enabled threat intelligence
            """
        },
        {
            "month": "Month 3",
            "title": "Securing Generative AI",
            "topics": """
            - LLM security fundamentals
            - Prompt injection awareness
            - AI application security
            - Enterprise AI risk management
            """
        },
        {
            "month": "Month 4",
            "title": "Incident Response and Capstone",
            "topics": """
            - AI-assisted incident response
            - Security automation concepts
            - Enterprise case studies
            - Applied capstone project
            """
        }
    ]

    for module in modules:

        with st.expander(
            module["month"] + " | " + module["title"]
        ):

            st.markdown(module["topics"])

    st.caption(
        "Proposed curriculum outline; not an approved "
        "IIIT Hyderabad syllabus."
    )

# ---------------------------
# REVENUE SIMULATION
# ---------------------------

elif page == "Revenue Simulation":

    st.title("Commercial Viability & Revenue Simulation")

    st.sidebar.subheader("Commercial Inputs")

    fee = st.sidebar.number_input(
        "Programme Fee (₹)",
        min_value=50000,
        max_value=300000,
        value=120000,
        step=5000
    )

    cohort = st.sidebar.slider(
        "Cohort Size",
        10,
        100,
        40
    )

    discount = st.sidebar.slider(
        "Average Discount (%)",
        0,
        30,
        0
    )

    cost = st.sidebar.number_input(
        "Estimated Programme Cost (₹)",
        min_value=0,
        value=2000000,
        step=100000
    )

    net_fee = fee * (1 - discount / 100)

    revenue = net_fee * cohort

    contribution = revenue - cost

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Gross Fee Revenue",
        f"₹{revenue / 100000:.2f} L"
    )

    col2.metric(
        "Estimated Programme Cost",
        f"₹{cost / 100000:.2f} L"
    )

    col3.metric(
        "Estimated Contribution",
        f"₹{contribution / 100000:.2f} L"
    )

    st.divider()

    st.subheader("Revenue Scenario Analysis")

    scenarios = pd.DataFrame({
        "Scenario": [
            "Conservative",
            "Base Case",
            "Optimistic"
        ],
        "Participants": [25, 40, 60]
    })

    scenarios["Revenue"] = (
        scenarios["Participants"] * net_fee
    )

    scenarios["Contribution"] = (
        scenarios["Revenue"] - cost
    )

    display_df = scenarios.copy()

    display_df["Revenue"] = display_df[
        "Revenue"
    ].apply(lambda x: f"₹{x / 100000:.2f} L")

    display_df["Contribution"] = display_df[
        "Contribution"
    ].apply(lambda x: f"₹{x / 100000:.2f} L")

    st.dataframe(
        display_df,
        hide_index=True,
        use_container_width=True
    )

    fig = px.bar(
        scenarios,
        x="Scenario",
        y="Revenue",
        color="Scenario",
        text="Revenue",
        title="Revenue Potential by Cohort Size"
    )

    fig.update_traces(
        texttemplate="₹%{text:,.0f}"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    if net_fee > 0:

        import math

        breakeven = math.ceil(cost / net_fee)

        st.metric(
            "Break-even Participants",
            breakeven
        )

    st.warning("""
    Commercial assumptions are illustrative.
    The default ₹20 lakh cost is a placeholder,
    not a validated institutional budget.
    Revenue excludes GST. Contribution is before
    any unmodelled costs.
    """)

# ---------------------------
# LAUNCH ROADMAP
# ---------------------------

elif page == "Launch Roadmap":

    st.title("90-Day Validation Roadmap")

    roadmap = pd.DataFrame({
        "Timeline": [
            "Days 1–15",
            "Days 16–30",
            "Days 31–45",
            "Days 46–60",
            "Days 61–75",
            "Days 76–90"
        ],
        "Activity": [
            "Market and competitor research",
            "Enterprise customer discovery",
            "Curriculum validation",
            "Pricing and commercial validation",
            "GTM and pilot planning",
            "Final go/no-go recommendation"
        ],
        "Expected Output": [
            "Market opportunity assessment",
            "Customer demand insights",
            "Validated curriculum priorities",
            "Commercial business case",
            "Pilot launch plan",
            "Executive decision"
        ]
    })

    st.dataframe(
        roadmap,
        hide_index=True,
        use_container_width=True
    )

    st.subheader("Proposed Success Criteria")

    st.markdown("""
    - Evidence of demand from enterprise stakeholders
    - Clear differentiation from competing programmes
    - Validation of willingness to pay
    - Feasible faculty and delivery model
    - Commercially viable pilot cohort
    """)

# ---------------------------
# SOURCES & ASSUMPTIONS
# ---------------------------

elif page == "Sources & Assumptions":

    st.title("Sources & Assumptions")

    assumptions = pd.DataFrame({
        "Parameter": [
            "Programme duration",
            "Indicative fee",
            "Pilot cohort",
            "Base case revenue",
            "Validation period",
            "Programme cost"
        ],
        "Value": [
            "4 months",
            "₹1,20,000",
            "40 participants",
            "₹48,00,000",
            "90 days",
            "₹20,00,000"
        ],
        "Status": [
            "Proposed",
            "Proposed",
            "Proposed",
            "Calculated",
            "Proposed",
            "Illustrative placeholder"
        ]
    })

    st.dataframe(
        assumptions,
        hide_index=True,
        use_container_width=True
    )

    st.subheader("Research Sources")

    st.markdown("""
    1. [IIT Delhi – Cybersecurity and AI](https://cepqip.iitd.ac.in/post/program/certificate-programme-in-cybersecurity-and-ai)
    
    2. [IIT Hyderabad – Cybersecurity x GenAI](https://aicybercourse.ai.iith.ac.in/)
    
    3. [IIT Kharagpur – AI-Enabled Cybersecurity](https://www.futurense.com/iit-kharagpur/pg-certificate-in-ai-enabled-cybersecurity)
    
    4. [IIIT Hyderabad – ISAC Partnership](https://www.isacfoundation.org/blog-iiit-hyderabad-isac-mou-ai-cyber-security-talent)
    """)


    st.subheader("Key Risks")

    st.markdown("""
    - Overlap with existing IIIT Hyderabad offerings
    - Competition from established programmes
    - Unvalidated willingness to pay
    - Faculty and laboratory availability
    - Participant acquisition cost
    - Curriculum relevance to enterprise needs
    """)

