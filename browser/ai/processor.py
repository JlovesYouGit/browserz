import requests
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin, urlparse
from .models import ModelManager

class InformationProcessor:
    def __init__(self):
        self.model_manager = ModelManager()
        
    def extract_relevant_content(self, html_content, url):
        """Extract relevant content from HTML"""
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
            
        # Extract title
        title = ""
        title_tag = soup.find('title')
        if title_tag:
            title = title_tag.get_text().strip()
            
        # Extract main content (try common content containers)
        content_selectors = [
            'article', 
            '[role="main"]', 
            'main', 
            '.content', 
            '.post', 
            '.article-content'
        ]
        
        content = ""
        for selector in content_selectors:
            element = soup.select_one(selector)
            if element:
                content = element.get_text(separator=' ', strip=True)
                break
                
        # If no main content found, get body text
        if not content:
            body = soup.find('body')
            if body:
                content = body.get_text(separator=' ', strip=True)
                
        # Clean up content
        content = re.sub(r'\s+', ' ', content).strip()
        
        return {
            'url': url,
            'title': title,
            'content': content[:2000],  # Limit content length
            'word_count': len(content.split())
        }
    
    def filter_noise(self, content_data):
        """Filter noise from content using AI"""
        content = content_data.get('content', '')
        
        # Skip if content is too short
        if len(content) < 50:
            return False
            
        # Check for common noise patterns
        noise_patterns = [
            r'cookie\s*policy',
            r'terms\s*of\s*service',
            r'privacy\s*policy',
            r'all\srights\sreserved',
            r'©\s*\d{4}',
            r'subscribe\s*to\s*our\s*newsletter'
        ]
        
        content_lower = content.lower()
        for pattern in noise_patterns:
            if re.search(pattern, content_lower):
                # Check if it's the main content or just footer
                if len(content) < 500:
                    return False
                    
        return True
    
    def verify_information(self, content_data):
        """Verify information credibility"""
        # This would integrate with fact-checking systems
        # For now, we'll do basic verification
        content = content_data.get('content', '')
        
        # Check for excessive caps (often spam)
        caps_ratio = sum(1 for c in content if c.isupper()) / len(content) if content else 0
        if caps_ratio > 0.3:
            return False
            
        # Check for excessive exclamation marks
        exclamation_count = content.count('!')
        if exclamation_count > 5:
            return False
            
        return True
    
    def categorize_content(self, content_data):
        """Categorize content using AI"""
        title = content_data.get('title', '')
        content = content_data.get('content', '')
        
        # Combine title and content for classification
        text = f"{title} {content[:500]}"
        
        categories = [
            "politics",
            "finance", 
            "technology",
            "health",
            "science",
            "entertainment",
            "sports"
        ]
        
        # In a full implementation, this would use a classification model
        # For now, we'll use keyword matching
        category_scores = {}
        text_lower = text.lower()
        
        for category in categories:
            # Simple keyword matching (would be replaced with model-based classification)
            score = text_lower.count(category)
            category_scores[category] = score
            
        # Return category with highest score
        if category_scores and any(score > 0 for score in category_scores.values()):
            return max(category_scores, key=lambda x: category_scores[x])
        else:
            return "general"