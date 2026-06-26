class Validator:

    def __init__(self, browser, llm):

        self.browser = browser
        self.llm = llm

    def validate(self, checkpoint):

        page_text = (
            self.browser.page
            .locator("body")
            .inner_text()
        )

        prompt = f"""
Checkpoint:

{checkpoint}

Current page:

{page_text[:4000]}

Did the checkpoint succeed?

Return ONLY:

PASS

or

FAIL
"""

        result = self.llm.ask(prompt)

        return result.strip().upper()