import ollama


class AgentLLM:

    MODEL = "llama3"

    def ask(self, prompt):

        response = ollama.chat(
            model=self.MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]