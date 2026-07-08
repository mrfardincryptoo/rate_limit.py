import time

# Simulate a basic rate limiter for RPC endpoint requests
class RPCLimiter:
    def __init__(self, max_requests=3):
        self.max_requests = max_requests
        self.request_count = 0
        self.last_reset = time.time()

    def allow_request(self):
        current_time = time.time()
        # Reset counter every 10 seconds
        if current_time - self.last_reset > 10:
            self.request_count = 0
            self.last_reset = current_time
            
        if self.request_count < self.max_requests:
            self.request_count += 1
            return True
        return False

limiter = RPCLimiter()
print("Request 1:", limiter.allow_request())
print("Request 2:", limiter.allow_request())
print("Request 3:", limiter.allow_request())
print("Request 4 (Should be False):", limiter.allow_request())
