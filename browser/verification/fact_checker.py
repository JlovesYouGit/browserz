import re
import requests
from urllib.parse import urlparse

class FactChecker:
    def __init__(self):
        self.trusted_sources = [
            'bbc.com', 'reuters.com', 'apnews.com', 'nytimes.com', 
            'theguardian.com', 'wsj.com', 'bloomberg.com', 'ft.com',
            'scientificamerican.com', 'nature.com', 'sciencemag.org'
        ]
        
        self.fact_checking_sites = [
            'snopes.com', 'factcheck.org', 'politifact.com', 
            'fullfact.org', 'truth-or-fiction.com'
        ]
        
    def check_source_credibility(self, url):
        """Check the credibility of a source"""
        try:
            domain = urlparse(url).netloc.lower()
            
            # Remove www. prefix if present
            if domain.startswith('www.'):
                domain = domain[4:]
                
            # Check if it's a trusted source
            for trusted in self.trusted_sources:
                if trusted in domain:
                    return {'credible': True, 'score': 0.9, 'reason': 'Trusted news source'}
                    
            # Check if it's a known fact-checking site
            for fc_site in self.fact_checking_sites:
                if fc_site in domain:
                    return {'credible': True, 'score': 0.95, 'reason': 'Fact-checking organization'}
                    
            # Check for suspicious patterns
            suspicious_patterns = [
                r'(click|breaking|shocking|unbelievable).*news',
                r'celebrity.*death',
                r'you.*won\'?t.*believe',
                r'\.(tk|ml|ga|cf)$'  # Suspicious TLDs
            ]
            
            for pattern in suspicious_patterns:
                if re.search(pattern, domain):
                    return {'credible': False, 'score': 0.1, 'reason': 'Suspicious domain pattern'}
                    
            # Check domain age (simplified - would require whois in full implementation)
            # For now, we'll assume older domains (.com, .org, .edu, .gov) are more credible
            trusted_tlds = ['com', 'org', 'edu', 'gov', 'net']
            tld = domain.split('.')[-1]
            
            if tld in trusted_tlds:
                return {'credible': True, 'score': 0.7, 'reason': 'Established domain extension'}
            else:
                return {'credible': False, 'score': 0.3, 'reason': 'Non-traditional domain extension'}
                
        except Exception as e:
            return {'credible': False, 'score': 0.0, 'reason': f'Error checking source: {str(e)}'}
    
    def verify_claim(self, claim, context_url=None):
        """Verify a specific claim"""
        # In a full implementation, this would:
        # 1. Extract key claims from content
        # 2. Cross-reference with fact-checking databases
        # 3. Check primary sources
        # 4. Look for supporting evidence
        
        # For now, we'll do a simplified check
        suspicious_keywords = [
            'shocking', 'unbelievable', 'they don\'t want you to know',
            'one weird trick', 'miracle cure', 'get rich quick',
            'celebrity death', 'urgent', 'limited time'
        ]
        
        claim_lower = claim.lower()
        for keyword in suspicious_keywords:
            if keyword in claim_lower:
                return {
                    'verified': False, 
                    'confidence': 0.2, 
                    'reason': f'Contains suspicious keyword: {keyword}'
                }
                
        return {
            'verified': True, 
            'confidence': 0.8, 
            'reason': 'No obvious red flags detected'
        }
    
    def cross_reference_information(self, information):
        """Cross-reference information with multiple sources"""
        # This would connect to multiple APIs or scrape multiple sources
        # For now, returning a placeholder
        return {
            'consensus': True,
            'sources_checked': 3,
            'agreement_score': 0.85
        }