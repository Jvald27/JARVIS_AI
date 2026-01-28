import google.generativeai as genai

# Paste your key here again
API_KEY = "AIzaSyARsBlTxcAt0sFBW7IpWVyHac0y7XCGFHk"
genai.configure(api_key=API_KEY)

print("Checking available models...")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"- {m.name}")
except Exception as e:
    print(f"Error: {e}")