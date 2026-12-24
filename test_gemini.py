import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

for m in client.models.list():
    print(m.name)

r = client.models.generate_content(
    model=os.environ.get("GEMINI_MODEL", "gemini-3.5-flash"),
    contents="Say hi",
)
print(r.text)