from typing import Dict, List, Optional
import uuid
from datetime import datetime
from config import config

class ConversationManager:
    def __init__(self):
        self.conversations: Dict[str, Dict] = {}
    
    def create_conversation(self, conversation_type: str = "chat") -> str:
        """Create a new conversation and return its ID"""
        conversation_id = str(uuid.uuid4())
        self.conversations[conversation_id] = {
            "id": conversation_id,
            "type": conversation_type,  # "chat" or "roleplay"
            "messages": [],
            "created_at": datetime.now().isoformat(),
            "last_updated": datetime.now().isoformat(),
            "character": None,  # For roleplay scenarios
            "scenario": None,   # For roleplay scenarios
        }
        return conversation_id
    
    def get_conversation(self, conversation_id: str) -> Optional[Dict]:
        """Get a conversation by ID"""
        return self.conversations.get(conversation_id)
    
    def add_message(self, conversation_id: str, role: str, content: str) -> bool:
        """Add a message to a conversation"""
        if conversation_id not in self.conversations:
            return False
        
        conversation = self.conversations[conversation_id]
        conversation["messages"].append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        
        # Keep only the last N messages to prevent context overflow
        if len(conversation["messages"]) > config.MAX_CONVERSATION_HISTORY:
            conversation["messages"] = conversation["messages"][-config.MAX_CONVERSATION_HISTORY:]
        
        conversation["last_updated"] = datetime.now().isoformat()
        return True
    
    def get_messages(self, conversation_id: str) -> List[Dict[str, str]]:
        """Get messages from a conversation in the format expected by the model"""
        if conversation_id not in self.conversations:
            return []
        
        messages = []
        for msg in self.conversations[conversation_id]["messages"]:
            messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })
        
        return messages
    
    def set_roleplay_context(self, conversation_id: str, character: str = None, scenario: str = None) -> bool:
        """Set roleplay context for a conversation"""
        if conversation_id not in self.conversations:
            return False
        
        conversation = self.conversations[conversation_id]
        if character:
            conversation["character"] = character
        if scenario:
            conversation["scenario"] = scenario
        
        conversation["last_updated"] = datetime.now().isoformat()
        return True
    
    def get_roleplay_context(self, conversation_id: str) -> Dict[str, Optional[str]]:
        """Get roleplay context for a conversation"""
        if conversation_id not in self.conversations:
            return {"character": None, "scenario": None}
        
        conversation = self.conversations[conversation_id]
        return {
            "character": conversation.get("character"),
            "scenario": conversation.get("scenario")
        }
    
    def delete_conversation(self, conversation_id: str) -> bool:
        """Delete a conversation"""
        if conversation_id in self.conversations:
            del self.conversations[conversation_id]
            return True
        return False
    
    def list_conversations(self) -> List[Dict]:
        """List all conversations with basic info"""
        conversations = []
        for conv_id, conv_data in self.conversations.items():
            conversations.append({
                "id": conv_id,
                "type": conv_data["type"],
                "created_at": conv_data["created_at"],
                "last_updated": conv_data["last_updated"],
                "message_count": len(conv_data["messages"]),
                "character": conv_data.get("character"),
                "scenario": conv_data.get("scenario")
            })
        return conversations
    
    def clear_conversation(self, conversation_id: str) -> bool:
        """Clear all messages from a conversation but keep the conversation"""
        if conversation_id not in self.conversations:
            return False
        
        self.conversations[conversation_id]["messages"] = []
        self.conversations[conversation_id]["last_updated"] = datetime.now().isoformat()
        return True

# Global conversation manager instance
conversation_manager = ConversationManager()