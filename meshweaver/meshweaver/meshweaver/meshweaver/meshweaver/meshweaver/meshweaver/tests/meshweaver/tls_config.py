import ssl
import logging

class MeshTLSManager:
    """Configures TLS encryption contexts for secure peer-to-peer sockets."""
    def __init__(self, cert_file: str = "server.crt", key_file: str = "server.key"):
        self.cert_file = cert_file
        self.key_file = key_file

    def create_server_context(self) -> ssl.SSLContext:
        context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
        context.minimum_version = ssl.TLSVersion.TLSv1_2
        logging.info("Initialized TLS server security context.")
        return context

    def create_client_context(self) -> ssl.SSLContext:
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        return context
Use code with caution.
