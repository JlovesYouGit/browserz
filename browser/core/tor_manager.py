import stem.process
import stem.connection
import time
import os

class TorManager:
    def __init__(self, tor_path=None, tor_config=None):
        self.tor_process = None
        self.tor_path = tor_path or "tor"
        self.tor_config = tor_config or {}
        self.socks_port = self.tor_config.get('SOCKS_PORT', 9050)
        self.control_port = self.tor_config.get('CONTROL_PORT', 9051)
        
    def start_tor(self):
        """Start the Tor process"""
        try:
            # Configure Tor
            tor_config = {
                'SocksPort': str(self.socks_port),
                'ControlPort': str(self.control_port),
                'DataDirectory': self.tor_config.get('DATA_DIR', './tor_data'),
            }
            
            # Update with any additional config
            tor_config.update(self.tor_config)
            
            # Start Tor process
            self.tor_process = stem.process.launch_tor_with_config(
                config=tor_config,
                init_msg_handler=self._print_bootstrap_lines,
            )
            
            print("Tor started successfully")
            return True
        except Exception as e:
            print(f"Error starting Tor: {e}")
            return False
    
    def _print_bootstrap_lines(self, line):
        """Print Tor bootstrap progress"""
        if "Bootstrapped " in line:
            print(line)
    
    def stop_tor(self):
        """Stop the Tor process"""
        if self.tor_process:
            self.tor_process.terminate()
            self.tor_process = None
            print("Tor stopped")
    
    def stop(self):
        """Alias for stop_tor for consistency"""
        self.stop_tor()
    
    def get_proxy_settings(self):
        """Get proxy settings for browser configuration"""
        return {
            'http': f'socks5://127.0.0.1:{self.socks_port}',
            'https': f'socks5://127.0.0.1:{self.socks_port}'
        }
    
    def is_tor_running(self):
        """Check if Tor is running"""
        try:
            controller = stem.connection.connect(
                control_port=('127.0.0.1', self.control_port)
            )
            controller.close()
            return True
        except:
            return False