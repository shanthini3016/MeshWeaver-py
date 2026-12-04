import argparse
import asyncio
import logging

def parse_cli_arguments():
    """Parses terminal flags for starting a P2P MeshWeaver node."""
    parser = argparse.ArgumentParser(description="MeshWeaver P2P Async Task Broker CLI")
    parser.add_argument("--host", default="127.0.0.1", help="Local bind IP address")
    parser.add_argument("--port", type=int, default=8001, help="UDP/TCP port number")
    parser.add_argument("--peer", default=None, help="Bootstrap peer host:port")
    return parser.parse_args()

if __name__ == "__main__":
    args = parse_cli_arguments()
    logging.info(f"Launching MeshWeaver CLI on {args.host}:{args.port}")
Use code with caution.
