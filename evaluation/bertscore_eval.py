from bert_score import score


class BertScoreEvaluator:

    def evaluate(self, reference, candidate):

        precision, recall, f1 = score(
            [candidate],
            [reference],
            lang="en",
            verbose=False
        )

        return {
            "Precision": precision.item(),
            "Recall": recall.item(),
            "F1": f1.item()
        }