import ollama


class LocalLLM:

    def __init__(self, model_name: str = "llama3.1:8b"):
        self.model_name = model_name

    def generate_stream(
        self,
        messages: list,
        temperature: float = 0.7,
        max_tokens: int = 2048
    ):

        response = ollama.chat(
            model=self.model_name,
            messages=messages,
            stream=True,
            options={
                "temperature": temperature,
                "num_predict": max_tokens
            }
        )

        for chunk in response:

            content = chunk["message"]["content"]

            if content:
                yield content

    def check_connection(self):

        try:
            ollama.list()
            return True

        except Exception:
            return False



LocalLLMInstance = LocalLLM()
localLLMInstance.check_connection()