from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import subprocess
import time

class BrowserEngine:
    def __init__(self):
        self.driver = None
        self.options = self._configure_options()
        
    def _configure_options(self):
        """Configure browser options for enhanced privacy and functionality"""
        options = Options()
        
        # Basic privacy settings
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        
        # Disable various features that can leak information
        options.add_argument("--disable-web-security")
        options.add_argument("--disable-features=VizDisplayCompositor")
        options.add_argument("--disable-background-networking")
        
        # Proxy settings will be configured separately for Tor integration
        return options
        
    def initialize_driver(self):
        """Initialize the browser driver"""
        try:
            self.driver = webdriver.Chrome(options=self.options)
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            return True
        except Exception as e:
            print(f"Error initializing browser driver: {e}")
            return False
            
    def navigate_to(self, url):
        """Navigate to a specific URL"""
        if self.driver:
            try:
                self.driver.get(url)
                return True
            except Exception as e:
                print(f"Error navigating to {url}: {e}")
                return False
        return False
        
    def get_page_source(self):
        """Get the current page source"""
        if self.driver:
            return self.driver.page_source
        return None
        
    def close(self):
        """Close the browser"""
        if self.driver:
            self.driver.quit()