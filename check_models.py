import google.generativeai as genai

# Paste your actual Gemini API key inside the quotes
genai.configure(api_key="AIzaSyCsM5yg1XAGrjM3Lo12bS02wNS-JTQZ0HA")

print("Asking Google for available models...")
print("-" * 30)

for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(m.name)