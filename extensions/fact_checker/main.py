# Fact Checker Extension for Browserz

import re

class FactCheckerExtension:
    def __init__(self):
        self.trusted_sources = [
            "bbc.com", "reuters.com", "apnews.com", "nytimes.com",
            "theguardian.com", "wsj.com", "bloomberg.com"
        ]
        
        self.suspicious_patterns = [
            r"shocking", r"unbelievable", r"you won't believe",
            r"one weird trick", r"miracle cure", r"get rich quick"
        ]
        
    def check_source_credibility(self, url):
        """Check if a source is credible"""
        url_lower = url.lower()
        
        for source in self.trusted_sources:
            if source in url_lower:
                return {"credible": True, "score": 0.9}
                
        return {"credible": False, "score": 0.5}
        
    def detect_sensationalism(self, text):
        """Detect sensational language in text"""
        text_lower = text.lower()
        
        sensational_count = 0
        for pattern in self.suspicious_patterns:
            if re.search(pattern, text_lower):
                sensational_count += 1
                
        # Return a sensationalism score (0-1)
        return min(1.0, sensational_count / len(self.suspicious_patterns))

# Plugin interface functions
def init():
    """Initialize the fact checker plugin"""
    global fact_checker
    fact_checker = FactCheckerExtension()
    print("Fact Checker plugin initialized")

def verify_source(url):
    """Verify the credibility of a source"""
    if 'fact_checker' in globals():
        return fact_checker.check_source_credibility(url)
    return {"credible": False, "score": 0.0}

def check_sensationalism(text):
    """Check text for sensational language"""
    if 'fact_checker' in globals():
        return fact_checker.detect_sensationalism(text)
    return 0.0