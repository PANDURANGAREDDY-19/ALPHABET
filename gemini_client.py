import google.genai as genai
from typing import Optional
import config
from safety_engine import SafetyEngine

class GeminiClient:
    """Gemini Flash API client for ALPHABET"""
    
    def __init__(self):
        # Configure Gemini API
        self.client = genai.Client(api_key=config.GEMINI_API_KEY)
        
        # Model configuration
        self.model_config = {
            'model': config.GEMINI_MODEL,
            'generation_config': config.MODEL_CONFIG
        }
        
        # Initialize safety engine for response validation
        self.safety_engine = SafetyEngine()
    
    def get_response(self, user_query: str) -> str:
        """
        Get response from Gemini Flash for pharmacy operations query
        """
        try:
            # Construct full prompt with safety instructions
            full_prompt = f"{config.SYSTEM_PROMPT}\n\nUser Query: {user_query}"
            
            # Generate response using new API
            response = self.client.models.generate_content(
                model=config.GEMINI_MODEL,
                contents=[{'parts': [{'text': full_prompt}]}],
                config=config.MODEL_CONFIG
            )
            
            # Extract text from response
            if response.text:
                # Validate and add disclaimers
                validated_response = self.safety_engine.validate_response(response.text)
                return validated_response
            else:
                return self._get_fallback_response()
                
        except Exception as e:
            return self._handle_api_error(str(e))
    
    def _get_fallback_response(self) -> str:
        """Fallback response when API fails to generate content"""
        return """I apologize, but I'm unable to process your request at the moment. 

For pharmacy operational questions, please try rephrasing your query or consult with a licensed pharmacist directly.

For personalized medical advice, consult your pharmacist or healthcare provider."""
    
    def _handle_api_error(self, error_message: str) -> str:
        """Handle API errors gracefully"""
        if "safety" in error_message.lower():
            return config.REFUSAL_MESSAGE
        else:
            return f"""I encountered a technical issue while processing your request. 

Please try again in a moment, or contact a pharmacist directly for immediate assistance.

For personalized medical advice, consult your pharmacist or healthcare provider."""