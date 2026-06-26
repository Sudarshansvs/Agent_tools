from bs4 import BeautifulSoup


class UIAgent:

    def __init__(self, browser, llm):

        self.browser = browser
        self.llm = llm

    def get_visible_elements(self):

        html = self.browser.get_page_html()

        soup = BeautifulSoup(html, "html.parser")

        elements = []

        for tag in soup.find_all(
            ["button", "a", "input"]
        ):

            text = tag.get_text(strip=True)

            if text:

                elements.append(text)

        return elements

    def perform_step(self, step):

        page_text = self.browser.get_page_text()

        elements = self.get_visible_elements()

        prompt = f"""
You are a UI automation agent.

Goal:
{step}

Visible elements:
{elements[:100]}

Respond ONLY in JSON.

Example:

{{
 "action":"click",
 "target":"Latest Jobs"
}}

Supported actions:

click
success
fail
"""

        response = self.llm.ask(prompt)

        return response