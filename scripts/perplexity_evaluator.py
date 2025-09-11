# perplexity_evaluator.py
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
import math

# It is important that you have installed the necessary libraries:
# pip install transformers torch

def calculate_perplexity(text):
    """
    Calculates the perplexity score of a given text using a pre-trained language model.
    A lower perplexity score indicates a better model.
    """
    try:
        # Load a pre-trained model and tokenizer
        # 'gpt2' is a good, small model for perplexity scoring
        tokenizer = AutoTokenizer.from_pretrained("gpt2")
        model = AutoModelForCausalLM.from_pretrained("gpt2")
        
        # Tokenize the text and move to the appropriate device
        encodings = tokenizer(text, return_tensors="pt")
        input_ids = encodings.input_ids
        
        # Calculate negative log-likelihood
        with torch.no_grad():
            outputs = model(input_ids, labels=input_ids)
            neg_log_likelihood = outputs.loss
        
        # Calculate perplexity
        perplexity = math.exp(neg_log_likelihood)
        
        return round(perplexity, 2)
    except Exception as e:
        return f"Error calculating perplexity: {e}"
