import json


class UIAgent:

    def __init__(self, browser, llm):

        self.browser = browser
        self.llm = llm

    def choose_element(self, goal):

        elements = self.browser.get_interactive_elements()

        listing = ""

        for e in elements:

            listing += (
                f"{e['index']}. "
                f"{e['text']}\n"
            )

        prompt = f"""
You are a browser agent.

Goal:
{goal}

Visible elements:

{listing}

Return ONLY JSON.

Example:

{{"element":3}}

or

{{"element":-1}}

If nothing matches return -1.
"""

        response = self.llm.ask(prompt)

        print(response)

        try:

            selected = json.loads(response)

            idx = selected["element"]

            if idx == -1:
                return None

            for e in elements:

                if e["index"] == idx:

                    return e

        except Exception:

            return None

    def click_for_goal(self, goal):

        element = self.choose_element(goal)

        if not element:

            return False

        try:

            element["locator"].click()

            self.browser.page.wait_for_timeout(
                2000
            )

            return True

        except:

            return False