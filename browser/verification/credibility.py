import re
from urllib.parse import urlparse

class CredibilityScorer:
    def __init__(self):
        self.domain_authority_data = {}  # Would be populated with real data in full implementation
        
    def score_source_credibility(self, url, content_data=None):
        """Score the credibility of a source and content"""
        domain = urlparse(url).netloc.lower()
        
        # Remove www. prefix
        if domain.startswith('www.'):
            domain = domain[4:]
            
        score = 0.5  # Neutral starting score
        factors = []
        
        # Domain-based factors
        if self._is_educational_domain(domain):
            score += 0.3
            factors.append("Educational institution domain")
            
        if self._is_government_domain(domain):
            score += 0.3
            factors.append("Government domain")
            
        if self._is_known_news_domain(domain):
            score += 0.2
            factors.append("Established news organization")
            
        # Content-based factors (if content data provided)
        if content_data:
            content = content_data.get('content', '')
            title = content_data.get('title', '')
            
            # Check for excessive advertising
            ad_density = self._calculate_ad_density(content)
            if ad_density > 0.3:
                score -= 0.2
                factors.append("High advertisement density")
                
            # Check for sensational language
            sensational_score = self._check_sensational_language(title + ' ' + content[:500])
            if sensational_score > 0.7:
                score -= 0.3
                factors.append("Sensational language detected")
                
            # Check for citation quality
            citation_quality = self._assess_citation_quality(content)
            score += citation_quality * 0.2
            factors.append(f"Citation quality score: {citation_quality:.2f}")
            
        # Ensure score is between 0 and 1
        score = max(0, min(1, score))
        
        return {
            'credibility_score': score,
            'factors': factors,
            'confidence': 0.8 if content_data else 0.6
        }
    
    def _is_educational_domain(self, domain):
        """Check if domain belongs to an educational institution"""
        return domain.endswith('.edu') or any(edu in domain for edu in [
            'university', 'college', 'academy', 'institute'
        ])
        
    def _is_government_domain(self, domain):
        """Check if domain belongs to a government institution"""
        return domain.endswith('.gov') or any(gov in domain for gov in [
            'government', 'gov', 'state', 'federal'
        ])
        
    def _is_known_news_domain(self, domain):
        """Check if domain belongs to a known news organization"""
        known_news_domains = [
            'bbc', 'reuters', 'apnews', 'nytimes', 'theguardian',
            'wsj', 'bloomberg', 'ft', 'scientificamerican', 'nature'
        ]
        return any(news_domain in domain for news_domain in known_news_domains)
        
    def _calculate_ad_density(self, content):
        """Calculate the density of advertising in content"""
        ad_keywords = [
            'buy now', 'limited time', 'click here', 'amazing deal',
            'discount', 'offer', 'sale', 'free shipping', 'guarantee'
        ]
        
        content_lower = content.lower()
        ad_matches = sum(content_lower.count(keyword) for keyword in ad_keywords)
        word_count = len(content.split())
        
        return ad_matches / word_count if word_count > 0 else 0
        
    def _check_sensational_language(self, text):
        """Check for sensational language (0-1 scale)"""
        sensational_phrases = [
            'shocking', 'unbelievable', 'you won\'t believe', 
            'one weird trick', 'miracle', 'urgent', 'breaking'
        ]
        
        text_lower = text.lower()
        sensational_count = sum(text_lower.count(phrase) for phrase in sensational_phrases)
        phrase_count = len(sensational_phrases)
        
        return min(1.0, sensational_count / phrase_count) if phrase_count > 0 else 0
        
    def _assess_citation_quality(self, content):
        """Assess the quality of citations in content (0-1 scale)"""
        # Look for citation patterns
        citation_patterns = [
            r'\[\d+\]',  # [1], [2], etc.
            r'\(\s*\d{4}\s*\)',  # (2023), ( 2022 )
            r'et\s+al\.',  # et al.
            r'doi:\s*\d+',  # doi: 12345
        ]
        
        citation_matches = sum(len(re.findall(pattern, content, re.IGNORECASE)) 
                              for pattern in citation_patterns)
        
        # Normalize by content length
        word_count = len(content.split())
        return min(1.0, citation_matches / (word_count / 100)) if word_count > 0 else 0