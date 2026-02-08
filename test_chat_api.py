import requests
import json

# Base URL for the backend
BASE_URL = "http://localhost:8000"

def test_chat_api():
    # Sample user ID (this would come from authentication in a real scenario)
    user_id = "test_user_123"
    
    print("Testing AI Chatbot functionality...")
    
    # Test 1: Add a task
    print("\n1. Testing adding a task...")
    response = requests.post(
        f"{BASE_URL}/api/{user_id}/chat",
        json={"message": "Add a task to buy groceries"},
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"Response: {result['response']}")
        print(f"Tool calls: {result['tool_calls']}")
    else:
        print(f"Error: {response.status_code} - {response.text}")
    
    # Test 2: List tasks
    print("\n2. Testing listing tasks...")
    response = requests.post(
        f"{BASE_URL}/api/{user_id}/chat",
        json={"conversation_id": result['conversation_id'], "message": "Show me all my tasks"},
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"Response: {result['response']}")
        print(f"Tool calls: {result['tool_calls']}")
    else:
        print(f"Error: {response.status_code} - {response.text}")
    
    # Test 3: Complete a task
    print("\n3. Testing completing a task...")
    response = requests.post(
        f"{BASE_URL}/api/{user_id}/chat",
        json={"conversation_id": result['conversation_id'], "message": "Mark the first task as complete"},
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"Response: {result['response']}")
        print(f"Tool calls: {result['tool_calls']}")
    else:
        print(f"Error: {response.status_code} - {response.text}")
    
    print("\nTesting completed!")

if __name__ == "__main__":
    test_chat_api()