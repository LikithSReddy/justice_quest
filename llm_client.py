import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class NemotronClient:
    def __init__(self):
        self.api_key = os.getenv("NVIDIA_API_KEY")
        self.model = os.getenv("NEMOTRON_MODEL")
        self.client = OpenAI(
            base_url="https://integrate.api.nvidia.com/v1",
            api_key=self.api_key
        )

    def get_completion(self, messages, temperature=0.7, max_tokens=4096, stream=True):
        # Step-3.5-Flash is optimized for speed and may not use the same 'thinking' parameters
        # as the large Nemotron-3 model. We'll simplify the request to maximize speed.
        params = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "top_p": 0.9,
            "max_tokens": max_tokens,
            "stream": stream
        }
        
        # Only add thinking parameters if we are using the large Nemotron model
        if "nemotron" in self.model.lower() and "super" in self.model.lower():
            params["extra_body"] = {
                "chat_template_kwargs": {"enable_thinking": True},
                "reasoning_budget": 16384
            }
            
        completion = self.client.chat.completions.create(**params)
        return completion

if __name__ == "__main__":
    client = NemotronClient()
    test_messages = [{"role": "user", "content": "Hello, explain the concept of Bailment briefly."}]
    response = client.get_completion(test_messages, stream=False)
    print(response.choices[0].message.content)
