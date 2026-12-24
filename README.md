# FALCON – Factuality-Aware Evaluation of Abstractive Summarization

**FALCON (Factuality-Aware Localized Comparison of NLP Evaluation Metrics for Abstractive Summarization)** is a Streamlit-based framework designed to evaluate and compare abstractive text summarization models using multiple evaluation metrics, including ROUGE, BERTScore, and Natural Language Inference (NLI)-based factuality assessment.

The project compares **BART** and **T5** to examine summary quality, semantic similarity, and factual consistency across different knowledge domains.

## Project Overview

Abstractive summarization generates concise summaries of lengthy documents while preserving their important information and meaning. However, evaluating generated summaries based only on text similarity does not guarantee factual correctness.

FALCON addresses this limitation by combining traditional evaluation metrics with factuality assessment and claim-level evidence analysis.

## Key Features

- **Abstractive Summarization:** Generates summaries using BART and T5 transformer models.
- **ROUGE Evaluation:** Measures lexical overlap using ROUGE-1, ROUGE-2, and ROUGE-L.
- **BERTScore Evaluation:** Evaluates semantic similarity using Precision, Recall, and F1-score.
- **Factuality Assessment:** Uses Natural Language Inference (NLI) to identify supported, unsupported, and contradictory claims.
- **Claim-Level Evidence Analysis:** Examines factual claims against the source text and provides supporting evidence.
- **Interactive Dashboard:** Provides a Streamlit interface to generate and compare summaries and evaluation results.

## Models Used

| Model | Pretrained Model |
|---|---|
| BART | facebook/bart-large-cnn |
| T5 | t5-small |

## Evaluation Metrics

| Metric | Purpose |
|---|---|
| ROUGE-1 | Measures unigram overlap |
| ROUGE-2 | Measures bigram overlap |
| ROUGE-L | Measures longest common subsequence |
| BERTScore Precision | Measures semantic relevance of generated tokens |
| BERTScore Recall | Measures semantic coverage |
| BERTScore F1 | Measures balanced semantic similarity |
| NLI Factuality | Evaluates factual consistency between source and summary |

## Knowledge Domains

The framework evaluates summarization across the following domains:

- Healthcare and AI
- Climate Change
- Cybersecurity
- Electric Vehicles (EVs)
- Blockchain

## Technology Stack

- **Programming Language:** Python
- **Frontend / Dashboard:** Streamlit
- **Deep Learning:** Hugging Face Transformers
- **Summarization Models:** BART and T5
- **Evaluation:** ROUGE, BERTScore, Natural Language Inference
- **Libraries:** PyTorch, Scikit-learn and supporting NLP libraries

## Project Structure

```text
FALCON-NLP-Summarization/
│
├── evaluation/
│   ├── bertscore_eval.py
│   ├── evidence_retriever.py
│   ├── factuality.py
│   └── rouge_eval.py
│
├── models/
│   └── summarizer.py
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/Moulya287/FALCON-NLP-Summarization.git
```

**2. Navigate to the project directory**

```bash
cd FALCON-NLP-Summarization
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the Streamlit application**

```bash
streamlit run app.py
```

The application will be accessible at:

`http://localhost:8501`

## Research Objective

The primary objective of FALCON is to investigate how different evaluation metrics assess abstractive summarization quality and whether combining semantic similarity with factuality assessment provides a more comprehensive evaluation.

The framework compares BART and T5 across multiple knowledge domains to analyze their performance in terms of summary quality, semantic similarity, and factual consistency.

## Conclusion

FALCON demonstrates a multi-dimensional approach to evaluating abstractive summarization by integrating lexical, semantic, and factuality-based evaluation techniques within an interactive framework.

By combining ROUGE, BERTScore, and NLI-based factuality assessment, the project aims to provide a more comprehensive understanding of summarization model performance.

---

**Project:** FALCON – Factuality-Aware Localized Comparison of NLP Evaluation Metrics for Abstractive Summarization

**Repository:** [FALCON-NLP-Summarization](https://github.com/Moulya287/FALCON-NLP-Summarization)
