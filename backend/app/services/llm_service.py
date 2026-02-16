from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import torch
from typing import Optional
import logging
from app.core.config import settings
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

class LLMService:
    """Service for LLM inference using open-source models"""
    
    def __init__(self, model_name: Optional[str] = None, device: Optional[str] = None):
        self.model_name = model_name or settings.LLM_MODEL
        self.device_str = device or settings.LLM_DEVICE
        self.model = None
        self.tokenizer = None
        self.pipeline = None
    
    async def initialize(self):
        """Load LLM model"""
        if self.model is not None:
            return  # Already initialized
        
        try:
            logger.info(f"Loading LLM model: {self.model_name}")
            logger.info(f"Device: {self.device_str}")
            
            # Determine device and dtype
            if self.device_str == "cuda" and torch.cuda.is_available():
                device_map = 0
                torch_dtype = torch.float16
                logger.info("Using GPU (CUDA)")
            else:
                device_map = -1
                torch_dtype = torch.float32
                logger.info("Using CPU")
            
            # Load tokenizer
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            
            # Load model
            self.model = AutoModelForCausalLM.from_pretrained(
                self.model_name,
                torch_dtype=torch_dtype,
                device_map="auto" if device_map == 0 else None,
                load_in_8bit=False
            )
            
            # Create pipeline
            self.pipeline = pipeline(
                "text-generation",
                model=self.model,
                tokenizer=self.tokenizer,
                device=device_map,
                torch_dtype=torch_dtype,
                return_full_text=False
            )
            
            logger.info(f"✅ LLM model loaded successfully")
            
        except Exception as e:
            logger.error(f"❌ Failed to load LLM model: {e}")
            raise RuntimeError(f"Failed to load LLM model: {e}")
    
    def generate_response(
        self,
        prompt: str,
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None
    ) -> str:
        """Generate response from LLM"""
        if self.pipeline is None:
            raise RuntimeError("LLM not initialized. Call initialize() first.")
        
        max_tokens = max_tokens or settings.LLM_MAX_TOKENS
        temperature = temperature or settings.LLM_TEMPERATURE
        
        try:
            outputs = self.pipeline(
                prompt,
                max_new_tokens=max_tokens,
                temperature=temperature,
                do_sample=True,
                top_p=0.95,
                return_full_text=False
            )
            
            response = outputs[0]['generated_text'].strip()
            return response
            
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            raise
    
    async def close(self):
        """Cleanup resources"""
        try:
            if self.model is not None:
                del self.model
                self.model = None
            if self.tokenizer is not None:
                del self.tokenizer
                self.tokenizer = None
            if self.pipeline is not None:
                del self.pipeline
                self.pipeline = None
            
            # Clear GPU memory if using CUDA
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
            
            logger.info("LLM model unloaded")
        except Exception as e:
            logger.error(f"Error during cleanup: {e}")

# Singleton instance
llm_service = LLMService()