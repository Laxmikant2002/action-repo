"""
Sample Python code for webhook testing
This file can be modified to trigger push events
"""

def hello_webhook():
    """Sample function for testing"""
    return "Hello from action-repo!"

def calculate_sum(a, b):
    """Another sample function"""
    return a + b

if __name__ == "__main__":
    print(hello_webhook())
    print(f"2 + 3 = {calculate_sum(2, 3)}")