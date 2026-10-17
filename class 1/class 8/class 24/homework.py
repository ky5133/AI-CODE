import os
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

import sys
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from colorama import Fore, Style, init

init(autoreset=True)
sys.stdout.reconfigure(encoding="utf-8")

DEFAULT_MODEL = "facebook/bart-large-cnn"
_models = {}  # cache so each model loads only once

def load_model(model_name):
    if model_name not in _models:
        print(Fore.BLUE + f"Loading model {model_name} (first time may download ~1.6 GB)...")
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
        model.eval()
        _models[model_name] = (tokenizer, model)
    return _models[model_name]

def summarize_text(text, min_length, max_length, model_name=DEFAULT_MODEL):
    print(Fore.BLUE + Style.BRIGHT + f"\nPerforming AI summarization using model: {model_name}...")
    try:
        tokenizer, model = load_model(model_name)
        inputs = tokenizer(text, return_tensors="pt", truncation=True, max_length=1024)
        with torch.no_grad():
            output_ids = model.generate(
                **inputs,
                min_length=min_length,
                max_length=max_length,
                num_beams=4,
                early_stopping=True,
            )
        return tokenizer.decode(output_ids[0], skip_special_tokens=True)
    except Exception as e:
        print(Fore.RED + f"Error during summarization: {e}")
        return None

if __name__ == "__main__":
    print(Fore.GREEN + Style.BRIGHT + "Hi there! Welcome to the AI Summarizer App.")
    user_name = input("Please enter your name: ").strip() or "User"
    print(Fore.GREEN + f"Welcome, {user_name}! Let's give your text some AI magic ✨.")

    print(Fore.YELLOW + "\nPlease enter the text you want to summarize:")
    user_text = input("> ").strip()
    if not user_text:
        print(Fore.RED + "No text provided. Exiting the program.")
        sys.exit()

    print(Fore.YELLOW + "\nEnter the model name (e.g., facebook/bart-large-cnn):")
    model_choice = input("Model name (blank for default): ").strip() or DEFAULT_MODEL

    print(Fore.YELLOW + "\nChoose your summarization style:")
    print("1. Standard summary (quick and concise)")
    print("2. Detailed summary (more comprehensive)")
    style_choice = input("Enter 1 or 2 (default is 1): ").strip()

    if style_choice == "2":
        min_length, max_length = 100, 200
        print(Fore.BLUE + Style.BRIGHT + "Using detailed summarization...")
    else:
        min_length, max_length = 50, 150
        print(Fore.BLUE + Style.BRIGHT + "Using standard summarization...")

    summary = summarize_text(user_text, min_length, max_length, model_name=model_choice)
    if summary:
        print(Fore.GREEN + Style.BRIGHT + f"\nAI Summarizer Output for {user_name}:")
        print(Fore.GREEN + summary)
    else:
        print(Fore.RED + "Failed to generate summary. Please try again.")