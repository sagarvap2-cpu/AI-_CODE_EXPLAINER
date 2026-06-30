import os
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def explain_code(code, language, model):

    prompt = f"""
You are an expert software engineer and programming teacher.

Analyze the following {language} code.

Provide the answer in this exact format:

# 📖 Overview

Explain what the program does.

# 📝 Line-by-Line Explanation

Explain the important lines clearly.

# ⚡ Time Complexity

Mention the time complexity.

# 💾 Space Complexity

Mention the space complexity.

# 🐞 Possible Bugs

Mention possible bugs or edge cases.

# 💡 Improvements

Suggest improvements.

# ✅ Best Practices

Mention coding best practices.

CODE:

{code}
"""

    response = client.chat.completions.create(
       model=model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=1800
    )

    return response.choices[0].message.content