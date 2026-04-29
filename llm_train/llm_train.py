from transformers import AutoTokenizer, AutoModelForCausalLM, Trainer, TrainingArguments
from datasets import Dataset
from peft import LoraConfig, get_peft_model
import torch

# 1️⃣ Load base model
model_name = "gpt2"

tokenizer = AutoTokenizer.from_pretrained(model_name)
tokenizer.pad_token = tokenizer.eos_token

model = AutoModelForCausalLM.from_pretrained(model_name)
model.config.pad_token_id = tokenizer.pad_token_id
# 2️⃣ Sample shorthand dataset
data = {
    "input": [
        "pls send doc asap",
        "u r req to attend mtg"
    ],
    "output": [
        "please send the document as soon as possible",
        "you are required to attend the meeting"
    ]
}

dataset = Dataset.from_dict(data)

# 3️⃣ Tokenization function
def tokenize(example):
    prompt = f"Expand shorthand: {example['input']}\nFull form:"
    full_text = prompt + " " + example["output"]

    tokenized = tokenizer(
        full_text,
        truncation=True,
        padding="max_length",
        max_length=128
    )

    tokenized["labels"] = tokenized["input_ids"].copy()
    return tokenized
tokenized_dataset = dataset.map(tokenize)

# 4️⃣ Apply LoRA (PEFT)
lora_config = LoraConfig(
    r=8,
    lora_alpha=16,
    target_modules=["c_attn"],
    lora_dropout=0.1,
    bias="none",
    task_type="CAUSAL_LM"
)

model = get_peft_model(model, lora_config)

# 5️⃣ Training arguments
training_args = TrainingArguments(
    output_dir="./results",
    per_device_train_batch_size=2,
    num_train_epochs=3,
    logging_steps=10,
    save_strategy="epoch"
)

# 6️⃣ Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset
)

trainer.train()

model.eval()

input_text = "Expand shorthand: pls send doc asap\nFull form:"
inputs = tokenizer(input_text, return_tensors="pt")

with torch.no_grad():
    outputs = model.generate(
        **inputs,
        max_new_tokens=20
    )

print(tokenizer.decode(outputs[0], skip_special_tokens=True))