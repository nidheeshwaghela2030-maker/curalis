from google import genai

# 1. Put your real API key here
client = genai.Client(api_key="YOUR_API_KEY_HERE")

# 2. This is how you use the model name correctly
response = client.models.generate_content(
    model="gemini-2.0-flash", 
    contents="Hello! Are you working?"
)

print(response.text)