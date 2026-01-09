import os
from abc import ABC, abstractmethod
import time

class ModelInterface(ABC):
    @abstractmethod
    def generate_response(self, prompt: str, api_key: str = None) -> str:
        """Generates a response from the model."""
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        """Returns the display name of the model."""
        pass


class GeminiModel(ModelInterface):
    def generate_response(self, prompt: str, api_key: str = None) -> str:
        import google.generativeai as genai
        
        if not api_key:
            return "Error: Google API Key is required."
            
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-pro')
            response = model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error connecting to Gemini: {str(e)}"

    @property
    def name(self) -> str:
        return "Google Gemini Pro"

class OpenAIModel(ModelInterface):
    def generate_response(self, prompt: str, api_key: str = None) -> str:
        from openai import OpenAI
        
        if not api_key:
            return "Error: OpenAI API Key is required."
            
        try:
            client = OpenAI(api_key=api_key)
            completion = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": prompt}
                ]
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"Error connecting to OpenAI: {str(e)}"

    @property
    def name(self) -> str:
        return "OpenAI GPT-3.5"
