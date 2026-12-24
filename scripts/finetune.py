"""Asli chhote model ko LoRA se fine-tune karo (data/train.jsonl par).

LoRA matlab poora model dobara train nahi hota — sirf chhota adapter
hissa seekhta hai, isliye kam computer/GPU me ho jata hai.

Pehle data ka format check karo (bina model download kiye):
    python scripts/finetune.py --dry-run

Asli training (GPU wala computer behtar hai, model download hoga):
    pip install torch transformers peft trl datasets accelerate
    python scripts/finetune.py --model Qwen/Qwen2.5-0.5B-Instruct --epochs 3

Dhyan do: 92 example se model sirf format aur thoda andaaz seekhega,
ChatGPT level nahi banega. Data badhao (500+ achhe example) to
nateeja behtar hoga. API key/token kabhi code ya repo me mat dalo.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRAIN_FILE = ROOT / "data" / "train.jsonl"
OUTPUT_DIR = ROOT / "output" / "lora-adapter"


def load_rows():
    rows = []
    for line in TRAIN_FILE.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def to_text(row):
    """Ek sawal-jawab ko model ke padhne layak text banao."""
    return (
        "### Sawaal:\n" + row["question"].strip() + "\n\n"
        "### Jawaab:\n" + row["answer"].strip()
    )


def dry_run(rows):
    print(f"Train example: {len(rows)}")
    topics = {}
    for r in rows:
        topics[r["topic"]] = topics.get(r["topic"], 0) + 1
    print("Topic:", topics)
    print("\nPehla example model ko aise dikhega:\n")
    print(to_text(rows[0]))
    print("\nDry-run sahi hai. Asli training ke liye upar wale pip command chalao.")
    return 0


def train(rows, model_name, epochs):
    try:
        import torch
        from datasets import Dataset
        from peft import LoraConfig
        from transformers import AutoModelForCausalLM, AutoTokenizer
        from trl import SFTConfig, SFTTrainer
    except ImportError as e:
        print("Library gayab hai:", e.name)
        print("Pehle chalao: pip install torch transformers peft trl datasets accelerate")
        return 1

    print(f"Model load ho raha hai: {model_name}")
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
    )
    print("GPU hai" if torch.cuda.is_available() else "GPU nahi hai — training dheemi hogi")

    dataset = Dataset.from_list([{"text": to_text(r)} for r in rows])
    lora = LoraConfig(
        r=16,
        lora_alpha=32,
        lora_dropout=0.05,
        target_modules=["q_proj", "v_proj"],
        task_type="CAUSAL_LM",
    )
    config = SFTConfig(
        output_dir=str(OUTPUT_DIR),
        num_train_epochs=epochs,
        per_device_train_batch_size=2,
        gradient_accumulation_steps=4,
        learning_rate=2e-4,
        logging_steps=10,
        save_strategy="epoch",
        report_to=[],
    )
    trainer = SFTTrainer(
        model=model,
        args=config,
        train_dataset=dataset,
        peft_config=lora,
        processing_class=tokenizer,
    )
    trainer.train()
    trainer.save_model(str(OUTPUT_DIR))
    tokenizer.save_pretrained(str(OUTPUT_DIR))
    print(f"\nHo gaya. LoRA adapter yahan save hai: {OUTPUT_DIR}")
    print("Ab test.jsonl ke sawal model se poochh kar jawab check karo.")
    return 0


def main():
    parser = argparse.ArgumentParser(description="LoRA fine-tuning (chhota model)")
    parser.add_argument("--dry-run", action="store_true",
                        help="sirf data format check karo, model download nahi hoga")
    parser.add_argument("--model", default="Qwen/Qwen2.5-0.5B-Instruct",
                        help="Hugging Face ka chhota model naam")
    parser.add_argument("--epochs", type=int, default=3,
                        help="data kitni baar padhaya jaye")
    args = parser.parse_args()

    if not TRAIN_FILE.exists():
        print(f"File nahi mili: {TRAIN_FILE}")
        return 1
    rows = load_rows()
    if args.dry_run:
        return dry_run(rows)
    return train(rows, args.model, args.epochs)


if __name__ == "__main__":
    sys.exit(main())
