import google.generativeai as genai

# APNI KEY YAHAN DALO
API_KEY = ""

genai.configure(api_key=API_KEY)

print("Checking available models for you...")

try:
    # Google se list mangwa rahe hain
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(m.name)
            
except Exception as e:
    print("Error:", e)