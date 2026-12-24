import re
import torch

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)

from evaluation.evidence_retriever import EvidenceRetriever


class FactualityChecker:

    def __init__(self):

        self.model_name = (
            "MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli"
        )

        self.tokenizer = AutoTokenizer.from_pretrained(
            self.model_name
        )

        self.model = AutoModelForSequenceClassification.from_pretrained(
            self.model_name
        )

        self.model.eval()

        self.retriever = EvidenceRetriever()


    def split_into_claims(self, summary):

        claims = re.split(
            r'(?<=[.!?])\s+',
            summary.strip()
        )

        claims = [
            claim.strip()
            for claim in claims
            if len(claim.strip()) > 10
        ]

        return claims


    def get_label_scores(self, premise, hypothesis):

        inputs = self.tokenizer(
            premise,
            hypothesis,
            return_tensors="pt",
            truncation=True,
            max_length=512
        )

        with torch.no_grad():

            outputs = self.model(**inputs)

        probabilities = torch.softmax(
            outputs.logits,
            dim=-1
        )[0]

        labels = {
            self.model.config.id2label[i].lower():
            probabilities[i].item()
            for i in range(len(probabilities))
        }

        return labels


    def check_claim(self, article, claim):

        evidence = self.retriever.retrieve(
            article,
            claim,
            top_k=3
        )

        if not evidence:

            return {
                "claim": claim,
                "entailment": 0.0,
                "neutral": 1.0,
                "contradiction": 0.0,
                "status": "No Evidence",
                "evidence": []
            }


        best_result = None

        for item in evidence:

            scores = self.get_label_scores(
                item["sentence"],
                claim
            )

            entailment = scores.get(
                "entailment",
                0.0
            )

            neutral = scores.get(
                "neutral",
                0.0
            )

            contradiction = scores.get(
                "contradiction",
                0.0
            )

            result = {
                "claim": claim,
                "entailment": entailment,
                "neutral": neutral,
                "contradiction": contradiction,
                "evidence": item["sentence"],
                "retrieval_score": item["score"]
            }

            if best_result is None:

                best_result = result

            elif entailment > best_result["entailment"]:

                best_result = result


        if best_result["contradiction"] >= 0.60:

            status = "Contradicted"

        elif best_result["entailment"] >= 0.60:

            status = "Supported"

        else:

            status = "Uncertain"


        best_result["status"] = status

        return best_result


    def analyze_summary(self, article, summary):

        claims = self.split_into_claims(
            summary
        )

        results = []

        for claim in claims:

            result = self.check_claim(
                article,
                claim
            )

            results.append(result)


        if results:

            factuality_score = sum(
                result["entailment"]
                for result in results
            ) / len(results)

        else:

            factuality_score = 0.0


        return {
            "claims": results,
            "factuality_score": factuality_score
        }