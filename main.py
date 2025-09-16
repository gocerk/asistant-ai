from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import asyncio
import logging
from datetime import datetime
from contextlib import asynccontextmanager

from config import config
from model_handler import model_handler
from conversation_manager import conversation_manager
from models import (
    ChatRequest, ChatResponse, RoleplayRequest, RoleplayResponse,
    ConversationListResponse, ConversationHistoryResponse, ConversationInfo,
    ErrorResponse, HealthResponse, ModelInfoResponse, ChatMessage
)

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Starting up the API server...")
    try:
        await model_handler.load_model()
        logger.info("Model loaded successfully")
    except Exception as e:
        logger.error(f"Failed to load model: {str(e)}")
        raise
    
    yield
    
    # Shutdown
    logger.info("Shutting down the API server...")

# Create FastAPI app
app = FastAPI(
    title="Roleplay & Chat API",
    description="An uncensored API for roleplay and chat using Gemma-3-27B-IT",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Global exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error", "detail": str(exc)}
    )

@app.get("/", response_model=dict)
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Roleplay & Chat API",
        "version": "1.0.0",
        "description": "An uncensored API for roleplay and chat using Gemma-3-27B-IT",
        "endpoints": {
            "chat": "/chat",
            "roleplay": "/roleplay",
            "conversations": "/conversations",
            "health": "/health",
            "model_info": "/model-info"
        }
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        model_loaded=model_handler.model is not None,
        timestamp=datetime.now().isoformat()
    )

@app.get("/model-info", response_model=ModelInfoResponse)
async def get_model_info():
    """Get information about the loaded model"""
    if not model_handler.model:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    return ModelInfoResponse(
        model_name=config.MODEL_NAME,
        device=model_handler.device,
        max_length=config.MAX_LENGTH,
        temperature=config.TEMPERATURE,
        top_p=config.TOP_P,
        top_k=config.TOP_K
    )

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """General chat endpoint for uncensored conversations"""
    try:
        # Get or create conversation
        if request.conversation_id:
            if not conversation_manager.get_conversation(request.conversation_id):
                raise HTTPException(status_code=404, detail="Conversation not found")
            conversation_id = request.conversation_id
        else:
            conversation_id = conversation_manager.create_conversation("chat")
        
        # Add user message
        conversation_manager.add_message(conversation_id, "user", request.message)
        
        # Get conversation history
        messages = conversation_manager.get_messages(conversation_id)
        
        # Use custom system prompt or default
        system_prompt = request.system_prompt or config.SYSTEM_PROMPT_CHAT
        
        # Generate response
        response = await model_handler.generate_response(
            messages=messages,
            system_prompt=system_prompt,
            max_new_tokens=request.max_tokens
        )
        
        # Add assistant response to conversation
        conversation_manager.add_message(conversation_id, "assistant", response)
        
        # Get updated message count
        conversation = conversation_manager.get_conversation(conversation_id)
        message_count = len(conversation["messages"])
        
        return ChatResponse(
            response=response,
            conversation_id=conversation_id,
            message_count=message_count
        )
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/roleplay", response_model=RoleplayResponse)
async def roleplay(request: RoleplayRequest):
    """Roleplay endpoint for character-based interactions"""
    try:
        # Get or create conversation
        if request.conversation_id:
            if not conversation_manager.get_conversation(request.conversation_id):
                raise HTTPException(status_code=404, detail="Conversation not found")
            conversation_id = request.conversation_id
        else:
            conversation_id = conversation_manager.create_conversation("roleplay")
        
        # Set roleplay context if provided
        if request.character or request.scenario:
            conversation_manager.set_roleplay_context(
                conversation_id, 
                request.character, 
                request.scenario
            )
        
        # Get current roleplay context
        roleplay_context = conversation_manager.get_roleplay_context(conversation_id)
        
        # Build enhanced system prompt for roleplay
        system_prompt = config.SYSTEM_PROMPT_ROLEPLAY
        if roleplay_context["character"]:
            system_prompt += f"\n\nCharacter: {roleplay_context['character']}"
        if roleplay_context["scenario"]:
            system_prompt += f"\nScenario: {roleplay_context['scenario']}"
        
        # Add user message
        conversation_manager.add_message(conversation_id, "user", request.message)
        
        # Get conversation history
        messages = conversation_manager.get_messages(conversation_id)
        
        # Generate response
        response = await model_handler.generate_response(
            messages=messages,
            system_prompt=system_prompt,
            max_new_tokens=request.max_tokens
        )
        
        # Add assistant response to conversation
        conversation_manager.add_message(conversation_id, "assistant", response)
        
        # Get updated message count
        conversation = conversation_manager.get_conversation(conversation_id)
        message_count = len(conversation["messages"])
        
        return RoleplayResponse(
            response=response,
            conversation_id=conversation_id,
            character=roleplay_context["character"],
            scenario=roleplay_context["scenario"],
            message_count=message_count
        )
        
    except Exception as e:
        logger.error(f"Error in roleplay endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/conversations", response_model=ConversationListResponse)
async def list_conversations():
    """List all conversations"""
    conversations = conversation_manager.list_conversations()
    conversation_infos = [
        ConversationInfo(**conv) for conv in conversations
    ]
    return ConversationListResponse(conversations=conversation_infos)

@app.get("/conversations/{conversation_id}", response_model=ConversationHistoryResponse)
async def get_conversation_history(conversation_id: str):
    """Get conversation history"""
    conversation = conversation_manager.get_conversation(conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    messages = [
        ChatMessage(
            role=msg["role"],
            content=msg["content"],
            timestamp=msg.get("timestamp")
        )
        for msg in conversation["messages"]
    ]
    
    return ConversationHistoryResponse(
        conversation_id=conversation_id,
        type=conversation["type"],
        messages=messages,
        character=conversation.get("character"),
        scenario=conversation.get("scenario")
    )

@app.delete("/conversations/{conversation_id}")
async def delete_conversation(conversation_id: str):
    """Delete a conversation"""
    if not conversation_manager.delete_conversation(conversation_id):
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    return {"message": "Conversation deleted successfully"}

@app.post("/conversations/{conversation_id}/clear")
async def clear_conversation(conversation_id: str):
    """Clear all messages from a conversation"""
    if not conversation_manager.clear_conversation(conversation_id):
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    return {"message": "Conversation cleared successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=config.HOST,
        port=config.PORT,
        reload=config.DEBUG,
        log_level="info"
    )