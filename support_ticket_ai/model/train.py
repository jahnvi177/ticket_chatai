import pandas as pd

from transformers import (
    BertTokenizer,
    TFBertForSequenceClassification
)

MODEL = "bert-base-uncased"

tokenizer = BertTokenizer.from_pretrained(
    MODEL
)

model = TFBertForSequenceClassification.from_pretrained(
    MODEL,
    num_labels=4
)

data = pd.read_csv(
    "C:\Users\Anshika Singh\OneDrive\Desktop\support_ticket_ai\dataset\tickets.csv"
)

print(
    "Dataset Loaded :",
    len(data)
)

print(
    "Training Started"
)

# Add Tensorflow training here

model.save_pretrained(
    "./saved_model"
)

print(
    "Training Complete"
)