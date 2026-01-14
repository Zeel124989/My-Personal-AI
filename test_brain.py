import os
from groq import Groq

# -----------------------------------------------------------
# Yahan apni GROQ API Key paste karo
# -----------------------------------------------------------
API_KEY = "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"

try:
    # Connection bana rahe hain
    client = Groq(api_key=API_KEY)

    print("-------------------------------------------------")
    print("🚀 GROQ AI Connected! (Model: Llama 3.3)")
    print("   (Band karne ke liye 'exit' likho)")
    print("-------------------------------------------------")

    while True:
        user_input = input("\nTum: ")
        
        if user_input.lower() in ['exit', 'quit']:
            print("Bye!")
            break

        # AI se jawaab maang rahe hain (Latest Supported Model)
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": user_input,
                }
            ],
            # Ye naya aur powerful model hai
            model="llama-3.3-70b-versatile", 
        )

        # Jawaab print karo
        print(f"AI: {chat_completion.choices[0].message.content}")

except Exception as e:
    print(f"\nError aaya: {e}")