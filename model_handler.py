import torch
import os
from transformers import AutoTokenizer, AutoModelForCausalLM, GenerationConfig
from typing import List, Dict, Optional
import logging
from config import config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GemmaModelHandler:
    def __init__(self):
        self.tokenizer = None
        self.model = None
        self.device = None
        self.generation_config = None
        
    async def load_model(self):
        """Load the Gemma model and tokenizer"""
        try:
            logger.info(f"Loading model: {config.MODEL_NAME}")
            
            # Get Hugging Face token
            hf_token = config.HF_TOKEN or os.getenv("HF_TOKEN")
            if not hf_token and "gemma" in config.MODEL_NAME.lower():
                logger.warning("No Hugging Face token provided. Gemma models require authentication.")
                logger.info("Please set HF_TOKEN environment variable or update config.py")
            
            # Determine device
            if torch.cuda.is_available():
                self.device = "cuda"
                logger.info("Using CUDA GPU")
            else:
                self.device = "cpu"
                logger.info("Using CPU")
            
            # Load tokenizer
            self.tokenizer = AutoTokenizer.from_pretrained(
                config.MODEL_NAME,
                trust_remote_code=True,
                token=hf_token
            )
            
            # Load model
            self.model = AutoModelForCausalLM.from_pretrained(
                config.MODEL_NAME,
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
                device_map="auto" if self.device == "cuda" else None,
                trust_remote_code=True,
                token=hf_token
            )
            
            if self.device == "cpu":
                self.model = self.model.to(self.device)
            
            # Set up generation config
            self.generation_config = GenerationConfig(
                max_length=config.MAX_LENGTH,
                temperature=config.TEMPERATURE,
                top_p=config.TOP_P,
                top_k=config.TOP_K,
                do_sample=config.DO_SAMPLE,
                pad_token_id=self.tokenizer.eos_token_id,
                eos_token_id=self.tokenizer.eos_token_id,
            )
            
            logger.info("Model loaded successfully")
            
        except Exception as e:
            logger.error(f"Error loading model: {str(e)}")
            raise
    
    def format_conversation(self, messages: List[Dict[str, str]], system_prompt: str = None) -> str:
        """Format conversation history for Gemma model"""
        formatted_messages = []
        
        if system_prompt:
            formatted_messages.append(f"<start_of_turn>system\n{system_prompt}<end_of_turn>\n")
        
        for message in messages:
            role = message["role"]
            content = message["content"]
            
            if role == "user":
                formatted_messages.append(f"<start_of_turn>user\n{content}<end_of_turn>\n")
            elif role == "assistant":
                formatted_messages.append(f"<start_of_turn>model\n{content}<end_of_turn>\n")
        
        # Add the start of the assistant's response
        formatted_messages.append("<start_of_turn>model\n")
        
        return "".join(formatted_messages)
    
    async def generate_response(
        self, 
        messages: List[Dict[str, str]], 
        system_prompt: str = None,
        max_new_tokens: int = 1024
    ) -> str:
        """Generate a response from the model"""
        try:
            if not self.model or not self.tokenizer:
                raise ValueError("Model not loaded. Call load_model() first.")
            
            # Format the conversation
            prompt = self.format_conversation(messages, system_prompt)
            
            # Tokenize
            inputs = self.tokenizer.encode(prompt, return_tensors="pt").to(self.device)
            
            # Generate
            with torch.no_grad():
                outputs = self.model.generate(
                    inputs,
                    generation_config=self.generation_config,
                    max_new_tokens=max_new_tokens,
                    pad_token_id=self.tokenizer.eos_token_id,
                )
            
            # Decode the response
            response = self.tokenizer.decode(outputs[0][inputs.shape[1]:], skip_special_tokens=True)
            
            # Clean up the response
            response = response.strip()
            if response.endswith("<end_of_turn>"):
                response = response[:-13].strip()
            
            return response
            
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            raise

# Global model handler instance
model_handler = GemmaModelHandler()