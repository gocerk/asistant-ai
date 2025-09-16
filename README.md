# Roleplay & Chat API

An uncensored API for roleplay and chat interactions using Google's Gemma-3-27B-IT model. This API is designed to handle adult content, roleplay scenarios, and general chat without unnecessary content restrictions.

## Features

- **Uncensored Chat**: General conversation without content restrictions
- **Roleplay Mode**: Character-based interactions with scenario support
- **Conversation Memory**: Persistent conversation history
- **RESTful API**: Easy to integrate with any application
- **Auto Documentation**: Interactive API docs with Swagger UI
- **CORS Support**: Cross-origin requests enabled
- **GPU/CPU Support**: Automatic device detection

## Requirements

- Python 3.8+
- CUDA-compatible GPU (recommended) or CPU
- At least 16GB RAM (32GB+ recommended for GPU)
- ~54GB disk space for the model

## Installation

1. Clone or download this project
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Setup Hugging Face Token (Required for Gemma model):
```bash
python3 setup_token.py
```
Or manually set the environment variable:
```bash
export HF_TOKEN="your_hugging_face_token_here"
```

4. Run the API:
```bash
python3 run.py
```

The API will start on `http://localhost:8000` by default.

### Getting Hugging Face Access

1. Go to [Hugging Face Settings](https://huggingface.co/settings/tokens) and create a token
2. Request access to [google/gemma-2-27b-it](https://huggingface.co/google/gemma-2-27b-it)
3. Wait for approval (usually takes a few minutes to hours)
4. Use the setup script or set the HF_TOKEN environment variable

## API Endpoints

### Health & Info
- `GET /` - API information
- `GET /health` - Health check
- `GET /model-info` - Model information

### Chat
- `POST /chat` - General uncensored chat

### Roleplay
- `POST /roleplay` - Character-based roleplay

### Conversations
- `GET /conversations` - List all conversations
- `GET /conversations/{id}` - Get conversation history
- `DELETE /conversations/{id}` - Delete conversation
- `POST /conversations/{id}/clear` - Clear conversation messages

## Usage Examples

### General Chat

```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hello! How are you today?",
    "max_tokens": 1024
  }'
```

### Roleplay

```bash
curl -X POST "http://localhost:8000/roleplay" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hello there, what brings you to this tavern?",
    "character": "A mysterious hooded figure sitting in the corner of a medieval tavern",
    "scenario": "Fantasy medieval setting in a busy tavern",
    "max_tokens": 1024
  }'
```

### Continue Conversation

```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Tell me more about that topic",
    "conversation_id": "your-conversation-id-here"
  }'
```

## Request Parameters

### Chat Request
- `message` (required): Your message to the AI
- `conversation_id` (optional): Continue existing conversation
- `max_tokens` (optional): Maximum response length (default: 1024)
- `temperature` (optional): Response creativity (0.0-2.0)
- `system_prompt` (optional): Custom system prompt

### Roleplay Request
- `message` (required): Your message to the AI
- `conversation_id` (optional): Continue existing conversation
- `character` (optional): Character description
- `scenario` (optional): Roleplay scenario
- `max_tokens` (optional): Maximum response length (default: 1024)
- `temperature` (optional): Response creativity (0.0-2.0)

## Response Format

### Chat Response
```json
{
  "response": "AI response text",
  "conversation_id": "uuid-string",
  "message_count": 4
}
```

### Roleplay Response
```json
{
  "response": "AI roleplay response",
  "conversation_id": "uuid-string",
  "character": "Character description",
  "scenario": "Scenario description",
  "message_count": 6
}
```

## Configuration

Edit `config.py` to customize:

- Model settings (temperature, top_p, etc.)
- Server settings (host, port)
- System prompts
- Conversation limits

## Interactive Documentation

Once the server is running, visit:
- `http://localhost:8000/docs` - Swagger UI
- `http://localhost:8000/redoc` - ReDoc

## Python Client Example

```python
import requests

# Start a roleplay conversation
response = requests.post("http://localhost:8000/roleplay", json={
    "message": "I approach you cautiously",
    "character": "A skilled elven archer",
    "scenario": "Deep in an enchanted forest"
})

data = response.json()
print(f"AI: {data['response']}")
conversation_id = data['conversation_id']

# Continue the conversation
response = requests.post("http://localhost:8000/roleplay", json={
    "message": "I draw my bow and aim at the shadows",
    "conversation_id": conversation_id
})

data = response.json()
print(f"AI: {data['response']}")
```

## JavaScript/Web Example

```javascript
async function startRoleplay() {
    const response = await fetch('http://localhost:8000/roleplay', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            message: "Hello, I'm new to this realm",
            character: "A powerful sorceress",
            scenario: "A magical academy"
        })
    });
    
    const data = await response.json();
    console.log('AI Response:', data.response);
    return data.conversation_id;
}
```

## Performance Notes

- First request may take longer due to model loading
- GPU significantly improves response times
- Longer conversations use more memory
- Consider conversation limits for production use

## Troubleshooting

### Model Loading Issues
- Ensure sufficient RAM/VRAM
- Check CUDA installation for GPU support
- Verify internet connection for model download

### Memory Issues
- Reduce `MAX_LENGTH` in config
- Clear old conversations regularly
- Use CPU if GPU memory is insufficient

### Slow Responses
- Enable GPU acceleration
- Reduce `max_tokens` in requests
- Lower `temperature` for faster generation

## License

This project is for educational and research purposes. Please ensure compliance with your local laws and the model's usage terms.

## Disclaimer

This API is designed for adult users and may generate content that is not suitable for minors. Users are responsible for ensuring appropriate use and compliance with applicable laws and regulations.