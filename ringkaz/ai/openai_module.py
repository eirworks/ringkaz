import os
import openai
from dotenv import load_dotenv

def get_openai_client():
    """Initializes and returns the OpenAI client."""
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found in environment variables.")
    client = openai.OpenAI(api_key=api_key)
    return client

def send_openai_prompt(prompt: str) -> str:
    """
    Sends a prompt to the OpenAI API and returns the first assistant reply.

    Args:
        prompt: The user's prompt.

    Returns:
        The content of the first assistant message.
    """
    client = get_openai_client()
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # You can change the model if needed
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        # Extract the content of the first assistant message
        if response.choices and response.choices[0].message and response.choices[0].message.content:
            return response.choices[0].message.content
        else:
            return "No response received from OpenAI."
    except Exception as e:
        return f"An error occurred: {e}"

if __name__ == '__main__':
    # Example usage:
    # Make sure you have a .env file with OPENAI_API_KEY="your_api_key"
    test_prompt = "What is the capital of France?"
    reply = send_openai_prompt(test_prompt)
    print(f"Prompt: {test_prompt}")
    print(f"OpenAI Reply: {reply}")