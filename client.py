import os
import serpapi
from dotenv import load_dotenv

load_dotenv()

# Store your SerpApi key in a .env file (see .env.example)
SERPAPI_KEY = os.environ["SERPAPI_API_KEY"]

client = serpapi.Client(
    api_key=SERPAPI_KEY
)
