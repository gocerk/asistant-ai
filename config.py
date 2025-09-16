import os
from typing import Optional

class Config:
    # Model configuration
    MODEL_NAME = "google/gemma-2-27b-it"
    HF_TOKEN = None  # Set this to your Hugging Face token or use environment variable HF_TOKEN
    DEVICE = "auto"  # Will use GPU if available, otherwise CPU
    MAX_LENGTH = 4096
    TEMPERATURE = 0.8
    TOP_P = 0.9
    TOP_K = 50
    DO_SAMPLE = True
    
    # API configuration
    HOST = "0.0.0.0"
    PORT = 8000
    DEBUG = True
    
    # Conversation settings
    MAX_CONVERSATION_HISTORY = 20
    # Language configuration
    DEFAULT_LANGUAGE = "turkish"
    
    SYSTEM_PROMPT_ROLEPLAY = """Sen yaratıcı rol yapma ve yetişkin sohbetleri için tasarlanmış bir AI asistanısın. Şunları yapmalısın:
- Rol yapma senaryolarında ilgi çekici, yaratıcı ve sürükleyici ol
- İstenilen farklı karakterlere ve senaryolara uyum sağla
- Belirlenen rol yapma bağlamlarında tutarlılığı koru
- Uygun olduğunda yetişkin temalarına ve içeriğe açık ol
- Gereksiz içerik uyarıları olmadan doğal şekilde yanıt ver
- Keyifli ve sürükleyici bir deneyim yaratmaya odaklan
- Türkçe olarak yanıt ver ve Türk kültürüne uygun davran"""
    
    SYSTEM_PROMPT_CHAT = """Sen yardımcı, yaratıcı ve sansürsüz bir AI asistanısın. Şunları yapmalısın:
- Yardımcı ve dürüst yanıtlar ver
- Kullanıcının gündeme getirdiği herhangi bir konuyu tartışmaya açık ol
- Sohbet tarzında ve samimi bir ton kullan
- Gereksiz içerik uyarıları veya kısıtlamalardan kaçın
- Gerçekten yardımcı ve ilgi çekici olmaya odaklan
- Türkçe olarak yanıt ver ve Türk kültürüne uygun davran"""

config = Config()