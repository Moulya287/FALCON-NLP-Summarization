from rouge_score import rouge_scorer


class RougeEvaluator:

    def __init__(self):

        self.scorer = rouge_scorer.RougeScorer(
            ["rouge1", "rouge2", "rougeL"],
            use_stemmer=True
        )

    def evaluate(self, reference, candidate):

        scores = self.scorer.score(
            reference,
            candidate
        )

        return {
            "ROUGE-1": scores["rouge1"].fmeasure,
            "ROUGE-2": scores["rouge2"].fmeasure,
            "ROUGE-L": scores["rougeL"].fmeasure
        }