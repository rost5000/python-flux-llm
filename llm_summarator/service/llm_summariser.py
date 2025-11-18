from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from llm_summarator.domain import SummarizeRequest, SummarizeResponse

__tokenizer = AutoTokenizer.from_pretrained("sshleifer/distilbart-cnn-12-6")
__model = AutoModelForSeq2SeqLM.from_pretrained("sshleifer/distilbart-cnn-12-6")


def summarize_document(request: str) -> str:
    inputs = __tokenizer([request], max_length=1024, return_tensors="pt")
    summary_ids = __model.generate(inputs["input_ids"], num_beams=2, min_length=0, max_length=20)
    return __tokenizer.decode(summary_ids[0], skip_special_tokens=True, clean_up_tokenization_spaces=False)