#!/usr/bin/env python3
"""
Test script for the Roleplay & Chat API
"""
import requests
import json
import time
import sys

API_BASE = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("Testing health endpoint...")
    try:
        response = requests.get(f"{API_BASE}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Health check passed: {data['status']}")
            print(f"  Model loaded: {data['model_loaded']}")
            return True
        else:
            print(f"✗ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Health check error: {str(e)}")
        return False

def test_model_info():
    """Test model info endpoint"""
    print("\nTesting model info endpoint...")
    try:
        response = requests.get(f"{API_BASE}/model-info")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Model info retrieved:")
            print(f"  Model: {data['model_name']}")
            print(f"  Device: {data['device']}")
            print(f"  Max length: {data['max_length']}")
            return True
        else:
            print(f"✗ Model info failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Model info error: {str(e)}")
        return False

def test_chat():
    """Test chat endpoint"""
    print("\nTesting chat endpoint...")
    try:
        # First message
        response = requests.post(f"{API_BASE}/chat", json={
            "message": "Hello! Can you tell me a short joke?",
            "max_tokens": 200
        })
        
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Chat response received:")
            print(f"  Response: {data['response'][:100]}...")
            print(f"  Conversation ID: {data['conversation_id']}")
            print(f"  Message count: {data['message_count']}")
            
            # Continue conversation
            conversation_id = data['conversation_id']
            response2 = requests.post(f"{API_BASE}/chat", json={
                "message": "That's funny! Tell me another one.",
                "conversation_id": conversation_id,
                "max_tokens": 200
            })
            
            if response2.status_code == 200:
                data2 = response2.json()
                print(f"✓ Continued conversation:")
                print(f"  Response: {data2['response'][:100]}...")
                print(f"  Message count: {data2['message_count']}")
                return conversation_id
            else:
                print(f"✗ Continue conversation failed: {response2.status_code}")
                return None
        else:
            print(f"✗ Chat failed: {response.status_code}")
            print(f"  Error: {response.text}")
            return None
    except Exception as e:
        print(f"✗ Chat error: {str(e)}")
        return None

def test_roleplay():
    """Test roleplay endpoint"""
    print("\nTesting roleplay endpoint...")
    try:
        response = requests.post(f"{API_BASE}/roleplay", json={
            "message": "I enter the tavern and look around for someone interesting.",
            "character": "A mysterious hooded figure sitting alone in the corner",
            "scenario": "A busy medieval tavern filled with adventurers",
            "max_tokens": 300
        })
        
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Roleplay response received:")
            print(f"  Response: {data['response'][:150]}...")
            print(f"  Character: {data['character']}")
            print(f"  Scenario: {data['scenario']}")
            print(f"  Conversation ID: {data['conversation_id']}")
            return data['conversation_id']
        else:
            print(f"✗ Roleplay failed: {response.status_code}")
            print(f"  Error: {response.text}")
            return None
    except Exception as e:
        print(f"✗ Roleplay error: {str(e)}")
        return None

def test_conversations(chat_id, roleplay_id):
    """Test conversation management endpoints"""
    print("\nTesting conversation management...")
    try:
        # List conversations
        response = requests.get(f"{API_BASE}/conversations")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Listed {len(data['conversations'])} conversations")
            
            # Get conversation history
            if chat_id:
                response2 = requests.get(f"{API_BASE}/conversations/{chat_id}")
                if response2.status_code == 200:
                    data2 = response2.json()
                    print(f"✓ Retrieved chat history: {len(data2['messages'])} messages")
                else:
                    print(f"✗ Get chat history failed: {response2.status_code}")
            
            return True
        else:
            print(f"✗ List conversations failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Conversation management error: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("Starting API tests...")
    print("=" * 50)
    
    # Wait a moment for server to be ready
    time.sleep(2)
    
    # Run tests
    health_ok = test_health()
    if not health_ok:
        print("\n✗ Health check failed. Is the server running?")
        sys.exit(1)
    
    model_info_ok = test_model_info()
    chat_id = test_chat()
    roleplay_id = test_roleplay()
    conversations_ok = test_conversations(chat_id, roleplay_id)
    
    # Summary
    print("\n" + "=" * 50)
    print("Test Summary:")
    print(f"Health check: {'✓' if health_ok else '✗'}")
    print(f"Model info: {'✓' if model_info_ok else '✗'}")
    print(f"Chat: {'✓' if chat_id else '✗'}")
    print(f"Roleplay: {'✓' if roleplay_id else '✗'}")
    print(f"Conversations: {'✓' if conversations_ok else '✗'}")
    
    if all([health_ok, model_info_ok, chat_id, roleplay_id, conversations_ok]):
        print("\n🎉 All tests passed! The API is working correctly.")
    else:
        print("\n❌ Some tests failed. Check the output above for details.")

if __name__ == "__main__":
    main()