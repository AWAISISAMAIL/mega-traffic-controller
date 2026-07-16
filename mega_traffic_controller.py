import asyncio
import time

# Secure request handler
async def process_request(user_id, request_type):
    print(f"⚡ [INCOMING] User_{user_id} sent a request ({request_type})")

    # Simulate a database query or AI model processing time
    # Using await prevents the server from blocking other requests
    await asyncio.sleep(2.5)

    print(f"✅ [SUCCESS] Request from User_{user_id} completed successfully!")

async def main():
    print("🚀 Async Server Starting...")
    start_time = time.time()

    # Simulating 5 incoming requests
    # 4 are suspicious requests and 1 is a legitimate customer request
    requests = [
        process_request(1, "Suspicious_Request"),
        process_request(2, "Suspicious_Request"),
        process_request(3, "Suspicious_Request"),
        process_request(4, "Suspicious_Request"),
        process_request(5, "Legitimate_Customer"),
    ]

    # Run all requests concurrently
    await asyncio.gather(*requests)

    end_time = time.time()

    print(
        f"\n⏱️ Server Performance: Processed 5 requests in "
        f"{end_time - start_time:.2f} seconds."
    )
    print("🛡️ System Status: Server remained responsive under load.")

# Start the event loop
asyncio.run(main())