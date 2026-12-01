import os
from google import genai
from google.genai import types

def main():
    api_key = os.getenv("GEMINI_KEY")
    if not api_key:
        raise ValueError("API Key is invalid/missing")

    client = genai.Client(api_key=api_key,
                        http_options=types.HttpOptions(
                            api_version="v1beta"
    ))

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Explain benefits and cons for redis",
        config=types.GenerateContentConfig(
            system_instruction=["You are a professional Software Engineer with experties in designing scalable systems"],
            temperature=0.5,
            max_output_tokens=200
        )
    )

    print(response.text)

if __name__ == "__main__":
    main()