import os
from google import genai
from dotenv import load_dotenv

def get_google_genai_client():
    """Initializes and returns the Google Generative AI client."""
    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in environment variables.")
    
    client = genai.Client(api_key=api_key)
    return client

def send_google_genai_prompt(prompt: str) -> str:
    """
    Sends a prompt to the Google Generative AI API and returns the first assistant reply.

    Args:
        prompt: The user's prompt.

    Returns:
        The content of the first assistant message.
    """
    client = get_google_genai_client()
    try:
        # Use the client to generate content with the specified model
        response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
        
        # Extract the text from the response
        # The structure of the response might differ slightly, adjust as needed.
        # Assuming response.text is directly available or similar.
        # If not, we might need to inspect response.candidates[0].content.parts[0].text
        # For now, let's assume a simpler structure based on common patterns.
        
        # Based on typical genai library usage, response.text might not be directly available.
        # Let's revert to the previous extraction method if this fails, but try this first.
        if response.candidates and response.candidates[0].content and response.candidates[0].content.parts:
            return response.candidates[0].content.parts[0].text
        else:
            return "No response received from Google Generative AI."
    except Exception as e:
        return f"An error occurred: {e}"

if __name__ == '__main__':
    # Example usage:
    # Make sure you have a .env file with GOOGLE_API_KEY="your_api_key"
    test_prompt = "What is the capital of Japan?"
    reply = send_google_genai_prompt(test_prompt)
    print(f"Prompt: {test_prompt}")
    print(f"Google Generative AI Reply: {reply}")