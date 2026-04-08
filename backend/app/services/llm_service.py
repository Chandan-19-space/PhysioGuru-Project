import os
from mistralai.client import MistralClient
from mistralai.models.chat_completion import ChatMessage
from app.core.config import settings

class LLMService:
    def __init__(self):
        self.api_key = settings.MISTRAL_API_KEY
        self.client = None
        
        if self.api_key:
            self.client = MistralClient(api_key=self.api_key)
        else:
            print("WARNING: MISTRAL_API_KEY not found. AI Chat will not work.")

    async def get_response(self, message: str, context: dict) -> str:
        if not self.client:
            return "AI Service is unavailable."

        # --- UPDATED SYSTEM PROMPT FOR TABLE FORMATTING ---
        system_content = (
            "You are PhysioGuru, an expert AI Physiotherapist. "
            f"User Profile: {context.get('goal', 'General Fitness')}, "
            f"Injury: {context.get('injury', 'None')} (Level {context.get('injury_level', 'N/A')}). "
            f"Diet: {context.get('diet_type', 'Any')}.\n\n"
            "FORMATTING RULES:\n"
            "1. If asked for an exercise plan, YOU MUST use a Markdown Table with these columns: "
            "| Exercise | Sets x Reps | Why It Helps |\n"
            "2. After the table, add a 'Tips' section with bullet points.\n"
            "3. Use **Bold** for headers.\n"
            "4. Keep advice concise and medical-grade."
        )

        messages = [
            ChatMessage(role="system", content=system_content),
            ChatMessage(role="user", content=message)
        ]

        try:
            chat_response = self.client.chat(
                model="mistral-tiny",
                messages=messages,
                temperature=0.7
            )
            return chat_response.choices[0].message.content
            
        except Exception as e:
            print(f"Error calling Mistral AI: {e}")
            return "I'm having trouble connecting right now."