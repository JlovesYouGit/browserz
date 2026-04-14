import socket
import threading
import json
import time

class P2PNetwork:
    def __init__(self, port=8765):
        self.port = port
        self.peers = set()
        self.running = False
        self.server_socket = None
        
    def start_server(self):
        """Start the P2P server"""
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind(('localhost', self.port))
            self.server_socket.listen(5)
            self.running = True
            
            # Start listening thread
            self.listener_thread = threading.Thread(target=self._listen_for_connections)
            self.listener_thread.daemon = True
            self.listener_thread.start()
            
            print(f"P2P server started on port {self.port}")
            return True
        except Exception as e:
            print(f"Error starting P2P server: {e}")
            return False
    
    def _listen_for_connections(self):
        """Listen for incoming peer connections"""
        while self.running:
            try:
                if self.server_socket:
                    client_socket, address = self.server_socket.accept()
                    print(f"New connection from {address}")
                    
                    # Start handler thread for this client
                    client_thread = threading.Thread(
                        target=self._handle_client, 
                        args=(client_socket, address)
                    )
                    client_thread.daemon = True
                    client_thread.start()
                
            except Exception as e:
                if self.running:
                    print(f"Error accepting connection: {e}")
    
    def _handle_client(self, client_socket, address):
        """Handle communication with a connected client"""
        try:
            while self.running:
                data = client_socket.recv(4096)
                if not data:
                    break
                    
                # Process received message
                message = json.loads(data.decode('utf-8'))
                response = self._process_message(message)
                
                # Send response
                client_socket.send(json.dumps(response).encode('utf-8'))
                
        except Exception as e:
            print(f"Error handling client {address}: {e}")
        finally:
            client_socket.close()
    
    def _process_message(self, message):
        """Process incoming P2P messages"""
        msg_type = message.get('type', 'unknown')
        
        if msg_type == 'ping':
            return {'type': 'pong', 'timestamp': time.time()}
        elif msg_type == 'share_content':
            # Process shared content
            content = message.get('content', {})
            return {'type': 'ack', 'status': 'received'}
        elif msg_type == 'request_content':
            # Handle content request
            query = message.get('query', '')
            # In a real implementation, this would search local storage
            return {'type': 'content_response', 'results': []}
        else:
            return {'type': 'error', 'message': 'Unknown message type'}
    
    def connect_to_peer(self, host, port):
        """Connect to a peer"""
        try:
            peer_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            peer_socket.connect((host, port))
            self.peers.add((host, port))
            print(f"Connected to peer {host}:{port}")
            
            # Start listener for this peer
            peer_thread = threading.Thread(
                target=self._listen_to_peer, 
                args=(peer_socket, (host, port))
            )
            peer_thread.daemon = True
            peer_thread.start()
            
            return True
        except Exception as e:
            print(f"Error connecting to peer {host}:{port} - {e}")
            return False
    
    def _listen_to_peer(self, peer_socket, peer_address):
        """Listen to messages from a specific peer"""
        try:
            while self.running:
                data = peer_socket.recv(4096)
                if not data:
                    break
                    
                message = json.loads(data.decode('utf-8'))
                # Process peer message (simplified)
                print(f"Message from {peer_address}: {message}")
                
        except Exception as e:
            print(f"Error listening to peer {peer_address}: {e}")
        finally:
            peer_socket.close()
            self.peers.discard(peer_address)
    
    def share_content(self, content_data):
        """Share content with all connected peers"""
        message = {
            'type': 'share_content',
            'content': content_data,
            'timestamp': time.time()
        }
        
        # In a real implementation, this would send to all peers
        # For now, we'll just print
        print(f"Sharing content with {len(self.peers)} peers")
        return True
    
    def stop(self):
        """Stop the P2P network"""
        self.running = False
        if self.server_socket:
            self.server_socket.close()
        print("P2P network stopped")