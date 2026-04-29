#!/usr/bin/env python3

import time
import signal
import sys
from datetime import datetime

def graceful_shutdown(signum, frame):
    print(f"[{datetime.now()}] Received stop signal. Shutting down gracefully...")
    sys.exit(0)

# Handle stop signals
signal.signal(signal.SIGTERM, graceful_shutdown)
signal.signal(signal.SIGINT, graceful_shutdown)

print(f"[{datetime.now()}] Python script started")

while True:
    print(f"[{datetime.now()}] Python script is running...")
    time.sleep(10)
