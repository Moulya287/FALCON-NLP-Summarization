import streamlit as st
from models.summarizer import FalconSummarizer
from evaluation.rouge_eval import RougeEvaluator
from evaluation.bertscore_eval import BertScoreEvaluator
from evaluation.factuality import FactualityChecker


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="FALCON",
    page_icon="◾",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# PROFESSIONAL LIGHT UI
# ============================================================

st.markdown(
    """
    <style>

    /* ------------------------------
       GLOBAL
    ------------------------------ */

    .stApp {
        background: #f7f9fc;
        color: #172033;
    }

    .main .block-container {
        max-width: 1400px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    /* ------------------------------
       TOP HEADER
    ------------------------------ */

    .falcon-header {
        background: linear-gradient(
            135deg,
            #ffffff 0%,
            #f4f7fb 100%
        );

        border: 1px solid #e3e8f0;
        border-radius: 18px;
        padding: 28px 32px;
        margin-bottom: 28px;

        box-shadow:
            0 4px 18px rgba(30, 50, 80, 0.06);
    }

    .falcon-title {
        font-size: 42px;
        font-weight: 750;
        letter-spacing: -1.5px;
        color: #172033;
        margin-bottom: 4px;
    }

    .falcon-subtitle {
        font-size: 16px;
        font-weight: 500;
        color: #536174;
        line-height: 1.6;
        margin-top: 5px;
    }

    .falcon-description {
        font-size: 14px;
        color: #697689;
        margin-top: 12px;
        line-height: 1.6;
    }


    /* ------------------------------
       SECTION HEADERS
    ------------------------------ */

    h1, h2, h3 {
        color: #172033 !important;
    }

    h2 {
        font-size: 26px !important;
        font-weight: 700 !important;
        margin-top: 28px !important;
        margin-bottom: 16px !important;
    }

    h3 {
        font-size: 19px !important;
        font-weight: 650 !important;
    }


    /* ------------------------------
       TEXT AREAS
    ------------------------------ */

    .stTextArea textarea {
        background: #ffffff !important;
        color: #172033 !important;

        border: 1px solid #dce3ec !important;
        border-radius: 12px !important;

        padding: 14px !important;

        font-size: 14px !important;
        line-height: 1.6 !important;

        box-shadow:
            0 2px 8px rgba(30, 50, 80, 0.035);

        transition: all 0.2s ease;
    }

    .stTextArea textarea:focus {
        border: 1px solid #8ca4c7 !important;

        box-shadow:
            0 0 0 3px rgba(100, 130, 170, 0.12) !important;
    }

    .stTextArea label {
        color: #354154 !important;
        font-weight: 600 !important;
    }


    /* ------------------------------
       BUTTON
    ------------------------------ */

    .stButton > button {
        width: 100%;

        background: #253858;
        color: white;

        border: none;
        border-radius: 10px;

        padding: 12px 22px;

        font-size: 15px;
        font-weight: 650;

        box-shadow:
            0 4px 12px rgba(37, 56, 88, 0.18);

        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        background: #1d2d49;

        transform: translateY(-1px);

        box-shadow:
            0 6px 16px rgba(37, 56, 88, 0.22);
    }


    /* ------------------------------
       SUCCESS / WARNING / INFO
    ------------------------------ */

    .stAlert {
        border-radius: 12px !important;
        border: 1px solid #dfe5ed !important;
    }


    /* ------------------------------
       METRIC CARDS
    ------------------------------ */

    [data-testid="stMetric"] {
        background: #ffffff;

        border: 1px solid #e1e6ee;

        border-radius: 16px;

        padding: 20px 22px;

        box-shadow:
            0 4px 14px rgba(30, 50, 80, 0.055);
    }

    [data-testid="stMetricLabel"] {
        color: #687589 !important;
        font-size: 13px !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetricValue"] {
        color: #172033 !important;
        font-size: 30px !important;
        font-weight: 750 !important;
    }


    /* ------------------------------
       TABLES
    ------------------------------ */

    [data-testid="stTable"] {
        background: #ffffff;

        border: 1px solid #e1e6ee;

        border-radius: 14px;

        padding: 6px;

        box-shadow:
            0 4px 14px rgba(30, 50, 80, 0.045);
    }

    table {
        border-radius: 10px;
        overflow: hidden;
    }


    /* ------------------------------
       CLAIM ANALYSIS CARDS
    ------------------------------ */

    .claim-card {
        background: #ffffff;

        border: 1px solid #e2e7ef;

        border-radius: 14px;

        padding: 18px 20px;

        margin: 12px 0;

        box-shadow:
            0 3px 12px rgba(30, 50, 80, 0.045);
    }

    .claim-title {
        color: #172033;
        font-size: 15px;
        font-weight: 700;
        margin-bottom: 10px;
    }

    .claim-score {
        color: #5d6a7c;
        font-size: 13px;
        line-height: 1.7;
    }

    .claim-status {
        display: inline-block;

        margin-top: 10px;

        padding: 5px 10px;

        background: #f1f5f9;

        border: 1px solid #dce3eb;

        border-radius: 8px;

        color: #354154;

        font-size: 12px;

        font-weight: 650;
    }


    /* ------------------------------
       EVIDENCE
    ------------------------------ */

    [data-testid="stAlert"][kind="info"] {
        background: #f5f8fc !important;
    }


    /* ------------------------------
       DIVIDERS
    ------------------------------ */

    hr {
        border: none;
        border-top: 1px solid #e5e9ef;
        margin: 28px 0;
    }


    /* ------------------------------
       SPINNER
    ------------------------------ */

    .stSpinner {
        color: #253858 !important;
    }


    /* ------------------------------
       SMALL TEXT
    ------------------------------ */

    .section-description {
        color: #687589;
        font-size: 13px;
        line-height: 1.6;
        margin-bottom: 14px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# FALCON HEADER
# ============================================================

st.markdown(
    """
<div class="falcon-title">
    FALCON
</div>

<div class="falcon-subtitle">
    Factuality-Aware Localized Comparison of NLP Evaluation
    Metrics for Abstractive Summarization
</div>

<div class="falcon-description">
    A comparative NLP evaluation framework using BART and T5
    with ROUGE, BERTScore and Natural Language Inference-based
    factuality analysis.
</div>
""",
    unsafe_allow_html=True
)


# ============================================================
# SOURCE DOCUMENT
# ============================================================

st.header("1. Source Document")

st.markdown(
    '<div class="section-description">'
    'Provide the original document that will be summarized and used '
    'as the factual reference.'
    '</div>',
    unsafe_allow_html=True
)

article = st.text_area(
    "Enter or paste your article",
    height=300,
    placeholder="Paste a news article or document here..."
)


# ============================================================
# REFERENCE SUMMARY
# ============================================================

st.header("2. Reference Summary")

st.markdown(
    '<div class="section-description">'
    'Provide a human-written reference summary for comparison '
    'against the generated outputs.'
    '</div>',
    unsafe_allow_html=True
)

reference_summary = st.text_area(
    "Enter the reference summary",
    height=150,
    placeholder="Paste the human-written reference summary here..."
)


st.markdown("<br>", unsafe_allow_html=True)


# ============================================================
# GENERATE AND EVALUATE
# ============================================================

if st.button("Generate & Evaluate", type="primary"):

    if not article.strip():

        st.warning("Please enter an article first.")

    elif not reference_summary.strip():

        st.warning("Please enter a reference summary.")

    else:

        with st.spinner(
            "Generating BART and T5 summaries..."
        ):

            summarizer = FalconSummarizer()

            bart_summary = summarizer.generate_bart_summary(
                article
            )

            t5_summary = summarizer.generate_t5_summary(
                article
            )


        st.success(
            "BART and T5 summaries generated successfully."
        )


        # ====================================================
        # GENERATED SUMMARIES
        # ====================================================

        st.header("3. Generated Summaries")

        col1, col2 = st.columns(2)


        with col1:

            st.subheader("BART Summary")

            st.text_area(
                "facebook/bart-large-cnn",
                bart_summary,
                height=220
            )


        with col2:

            st.subheader("T5 Summary")

            st.text_area(
                "t5-small",
                t5_summary,
                height=220
            )


        # ====================================================
        # ROUGE
        # ====================================================

        rouge = RougeEvaluator()

        bart_rouge = rouge.evaluate(
            reference_summary,
            bart_summary
        )

        t5_rouge = rouge.evaluate(
            reference_summary,
            t5_summary
        )


        st.header("4. ROUGE Evaluation")

        st.markdown(
            '<div class="section-description">'
            'ROUGE measures lexical overlap between the generated '
            'and reference summaries.'
            '</div>',
            unsafe_allow_html=True
        )


        st.table(
            {
                "Metric": [
                    "ROUGE-1",
                    "ROUGE-2",
                    "ROUGE-L"
                ],
                "BART": [
                    round(bart_rouge["ROUGE-1"], 4),
                    round(bart_rouge["ROUGE-2"], 4),
                    round(bart_rouge["ROUGE-L"], 4)
                ],
                "T5": [
                    round(t5_rouge["ROUGE-1"], 4),
                    round(t5_rouge["ROUGE-2"], 4),
                    round(t5_rouge["ROUGE-L"], 4)
                ]
            }
        )


        # ====================================================
        # BERTSCORE
        # ====================================================

        st.header("5. BERTScore Evaluation")

        st.markdown(
            '<div class="section-description">'
            'BERTScore evaluates semantic similarity between the '
            'generated summary and the reference summary.'
            '</div>',
            unsafe_allow_html=True
        )


        with st.spinner("Calculating BERTScore..."):

            bertscore = BertScoreEvaluator()

            bart_bert = bertscore.evaluate(
                reference_summary,
                bart_summary
            )

            t5_bert = bertscore.evaluate(
                reference_summary,
                t5_summary
            )


        st.table(
            {
                "Metric": [
                    "Precision",
                    "Recall",
                    "F1"
                ],
                "BART": [
                    round(bart_bert["Precision"], 4),
                    round(bart_bert["Recall"], 4),
                    round(bart_bert["F1"], 4)
                ],
                "T5": [
                    round(t5_bert["Precision"], 4),
                    round(t5_bert["Recall"], 4),
                    round(t5_bert["F1"], 4)
                ]
            }
        )


        # ====================================================
        # FACTUALITY
        # ====================================================

        st.header("6. Factuality Analysis")

        st.markdown(
            '<div class="section-description">'
            'Each generated summary sentence is treated as a '
            'candidate claim and checked against the source '
            'article using Natural Language Inference (NLI).'
            '</div>',
            unsafe_allow_html=True
        )


        with st.spinner(
            "Checking factual consistency with the source..."
        ):

            factuality = FactualityChecker()

            bart_factuality = factuality.analyze_summary(
                article,
                bart_summary
            )

            t5_factuality = factuality.analyze_summary(
                article,
                t5_summary
            )


        # ====================================================
        # OVERALL FACTUALITY
        # ====================================================

        st.subheader("Overall Factuality")

        col1, col2 = st.columns(2)


        with col1:

            st.metric(
                "BART Factuality",
                f"{bart_factuality['factuality_score']:.2%}"
            )


        with col2:

            st.metric(
                "T5 Factuality",
                f"{t5_factuality['factuality_score']:.2%}"
            )


        # ====================================================
        # BART CLAIM ANALYSIS
        # ====================================================

        # ====================================================
        # BART CLAIM ANALYSIS
        # ====================================================

        st.subheader("BART Claim Analysis")

        for index, result in enumerate(
            bart_factuality["claims"],
            start=1
        ):

            st.markdown(
                f"""<div class="claim-card">
<div class="claim-title">
Claim {index}: {result['claim']}
</div>

<div class="claim-score">
Entailment: {result['entailment']:.3f}
&nbsp;&nbsp;|&nbsp;&nbsp;
Neutral: {result['neutral']:.3f}
&nbsp;&nbsp;|&nbsp;&nbsp;
Contradiction: {result['contradiction']:.3f}
</div>

<div class="claim-status">
Status: {result['status']}
</div>
</div>""",
                unsafe_allow_html=True
            )

            if result.get("evidence"):

                st.info(
                    f"Evidence: {result['evidence']}"
                )
        # ====================================================
        # T5 CLAIM ANALYSIS
        # ====================================================

        # ====================================================
        # T5 CLAIM ANALYSIS
        # ====================================================

        st.subheader("T5 Claim Analysis")

        for index, result in enumerate(
            t5_factuality["claims"],
            start=1
        ):

            st.markdown(
                f"""<div class="claim-card">
<div class="claim-title">
Claim {index}: {result['claim']}
</div>

<div class="claim-score">
Entailment: {result['entailment']:.3f}
&nbsp;&nbsp;|&nbsp;&nbsp;
Neutral: {result['neutral']:.3f}
&nbsp;&nbsp;|&nbsp;&nbsp;
Contradiction: {result['contradiction']:.3f}
</div>

<div class="claim-status">
Status: {result['status']}
</div>
</div>""",
                unsafe_allow_html=True
            )

            if result.get("evidence"):

                st.info(
                    f"Evidence: {result['evidence']}"
                )