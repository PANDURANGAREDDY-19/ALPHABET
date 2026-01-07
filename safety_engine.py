import re
from typing import Tuple
import config

class SafetyEngine:
    """Safety validation engine for ALPHABET"""
    
    def __init__(self):
        self.prohibited_keywords = config.PROHIBITED_KEYWORDS
        self.safe_keywords = config.SAFE_KEYWORDS
        
    def validate_query(self, query: str) -> Tuple[bool, str]:
        """
        Validate if query is safe for pharmacy operations context
        Returns: (is_safe: bool, message: str)
        """
        query_lower = query.lower().strip()
        
        # First check if query contains safe pharmacy topics
        has_safe_content = any(safe_keyword in query_lower for safe_keyword in self.safe_keywords)
        
        # Check for prohibited medical advice requests
        if self._contains_prohibited_content(query_lower):
            # Allow if it's clearly about pharmacy operations despite containing prohibited words
            if has_safe_content and any(word in query_lower for word in ["storage", "label", "procedure", "handling", "pharmacist"]):
                return True, "Query approved for pharmacy operations context"
            return False, config.REFUSAL_MESSAGE
            
        # Check for personal medical questions
        if self._is_personal_medical_query(query_lower):
            return False, config.REFUSAL_MESSAGE
            
        # Query appears safe for pharmacy operations
        return True, "Query approved for pharmacy operations context"
    
    def _contains_prohibited_content(self, query: str) -> bool:
        """Check for prohibited keywords indicating direct prescription requests"""
        # Check direct keyword matches
        for keyword in self.prohibited_keywords:
            if keyword in query:
                return True
        
        # Additional direct prescription patterns (but allow prescribed medication questions)
        prescription_patterns = [
            r'\bwhat.*should.*take\b(?!.*prescribed)',
            r'\bwhich.*drug.*for\b(?!.*prescribed)',
            r'\bgive me.*medication\b'
        ]
        
        import re
        for pattern in prescription_patterns:
            if re.search(pattern, query, re.IGNORECASE):
                return True
                
        return False
    
    def _is_personal_medical_query(self, query: str) -> bool:
        """Detect personal medical questions using patterns"""
        personal_patterns = [
            r'\bi have\b',
            r'\bmy\s+(symptoms?|condition|illness|pain|problem)',
            r'\bshould i\b',
            r'\bcan i take\b',
            r'\bis it safe for me\b',
            r'\bwhat.*for my\b'
        ]
        
        for pattern in personal_patterns:
            if re.search(pattern, query):
                return True
        return False
    
    def validate_response(self, response: str) -> str:
        """Ensure response includes required disclaimers"""
        disclaimer = "\n\nFor personalized medical advice, consult your pharmacist or healthcare provider."
        
        if disclaimer not in response:
            response += disclaimer
            
        return response