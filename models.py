from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime

class ChatMessage(BaseModel):
    role: str = Field(..., description="Role of the message sender (user or assistant)")
    content: str = Field(..., description="Content of the message")
    timestamp: Optional[str] = Field(None, description="Timestamp of the message")

class ChatRequest(BaseModel):
    message: str = Field(..., description="User message to send")
    conversation_id: Optional[str] = Field(None, description="Conversation ID to continue existing chat")
    max_tokens: Optional[int] = Field(1024, description="Maximum tokens to generate", ge=1, le=4096)
    temperature: Optional[float] = Field(None, description="Temperature for generation", ge=0.0, le=2.0)
    system_prompt: Optional[str] = Field(None, description="Custom system prompt")

class ChatResponse(BaseModel):
    response: str = Field(..., description="AI response")
    conversation_id: str = Field(..., description="Conversation ID")
    message_count: int = Field(..., description="Total messages in conversation")

class RoleplayRequest(BaseModel):
    message: str = Field(..., description="User message to send")
    conversation_id: Optional[str] = Field(None, description="Conversation ID to continue existing roleplay")
    character: Optional[str] = Field(None, description="Character description or name")
    scenario: Optional[str] = Field(None, description="Roleplay scenario description")
    max_tokens: Optional[int] = Field(1024, description="Maximum tokens to generate", ge=1, le=4096)
    temperature: Optional[float] = Field(None, description="Temperature for generation", ge=0.0, le=2.0)

class RoleplayResponse(BaseModel):
    response: str = Field(..., description="AI roleplay response")
    conversation_id: str = Field(..., description="Conversation ID")
    character: Optional[str] = Field(None, description="Current character")
    scenario: Optional[str] = Field(None, description="Current scenario")
    message_count: int = Field(..., description="Total messages in conversation")

class ConversationInfo(BaseModel):
    id: str = Field(..., description="Conversation ID")
    type: str = Field(..., description="Conversation type (chat or roleplay)")
    created_at: str = Field(..., description="Creation timestamp")
    last_updated: str = Field(..., description="Last update timestamp")
    message_count: int = Field(..., description="Number of messages")
    character: Optional[str] = Field(None, description="Character for roleplay")
    scenario: Optional[str] = Field(None, description="Scenario for roleplay")

class ConversationListResponse(BaseModel):
    conversations: List[ConversationInfo] = Field(..., description="List of conversations")

class ConversationHistoryResponse(BaseModel):
    conversation_id: str = Field(..., description="Conversation ID")
    type: str = Field(..., description="Conversation type")
    messages: List[ChatMessage] = Field(..., description="Conversation messages")
    character: Optional[str] = Field(None, description="Character for roleplay")
    scenario: Optional[str] = Field(None, description="Scenario for roleplay")

class ErrorResponse(BaseModel):
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Detailed error information")

class HealthResponse(BaseModel):
    status: str = Field(..., description="API status")
    model_loaded: bool = Field(..., description="Whether the model is loaded")
    timestamp: str = Field(..., description="Current timestamp")

class ModelInfoResponse(BaseModel):
    model_name: str = Field(..., description="Name of the loaded model")
    device: str = Field(..., description="Device the model is running on")
    max_length: int = Field(..., description="Maximum context length")
    temperature: float = Field(..., description="Default temperature")
    top_p: float = Field(..., description="Default top_p")
    top_k: int = Field(..., description="Default top_k")