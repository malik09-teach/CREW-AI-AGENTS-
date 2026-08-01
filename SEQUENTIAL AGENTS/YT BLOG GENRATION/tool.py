import os
from dotenv import load_dotenv
from crewai_tools import YoutubeChannelSearchTool

load_dotenv()

# Use local sentence-transformer embeddings (completely local, free, NO API key required)
config = {
    "embedding_model": {
        "provider": "sentence-transformer",
        "config": {
            "model_name": "all-MiniLM-L6-v2",
            "device": "cpu"
        }
    }
}

yt_tool = YoutubeChannelSearchTool(
    youtube_channel_handle='@SimplilearnOfficial',
    config=config
)
