from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


class FalconSummarizer:

    def __init__(self):

        self.bart_name = "facebook/bart-large-cnn"
        self.t5_name = "t5-small"

        self.bart_tokenizer = AutoTokenizer.from_pretrained(
            self.bart_name
        )

        self.bart_model = AutoModelForSeq2SeqLM.from_pretrained(
            self.bart_name
        )

        self.t5_tokenizer = AutoTokenizer.from_pretrained(
            self.t5_name
        )

        self.t5_model = AutoModelForSeq2SeqLM.from_pretrained(
            self.t5_name
        )

    def generate_bart_summary(self, text):

        inputs = self.bart_tokenizer(
            text,
            return_tensors="pt",
            truncation=True,
            max_length=1024
        )

        summary_ids = self.bart_model.generate(
            inputs["input_ids"],
            attention_mask=inputs["attention_mask"],
            max_length=130,
            min_length=30,
            num_beams=4,
            early_stopping=True
        )

        return self.bart_tokenizer.decode(
            summary_ids[0],
            skip_special_tokens=True
        )

    def generate_t5_summary(self, text):

        input_text = "summarize: " + text

        inputs = self.t5_tokenizer(
            input_text,
            return_tensors="pt",
            truncation=True,
            max_length=512
        )

        summary_ids = self.t5_model.generate(
            inputs["input_ids"],
            attention_mask=inputs["attention_mask"],
            max_length=130,
            min_length=30,
            num_beams=4,
            early_stopping=True
        )

        return self.t5_tokenizer.decode(
            summary_ids[0],
            skip_special_tokens=True
        )