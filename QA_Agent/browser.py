from playwright.sync_api import sync_playwright


class Browser:

    def __init__(self):

        self.pw = sync_playwright().start()

        self.browser = self.pw.chromium.launch(
            headless=False
        )

        self.page = self.browser.new_page()
        self.failed_apis = []

        self.page.on(
            "response",
            self.capture_response
        )

    def goto(self, url):

        self.page.goto(
            url,
            wait_until="networkidle"
        )

    def screenshot(self, name):

        self.page.screenshot(
            path=f"reports/screenshots/{name}.png"
        )

    def close(self):

        self.browser.close()
        self.pw.stop()
    def capture_response(self, response):

        if response.status >= 400:

            self.failed_apis.append({
                "url": response.url,
                "status": response.status
            })

    def get_interactive_elements(self):

        elements = []

        locators = self.page.locator(
            "button, a, input, textarea, select"
        )

        count = locators.count()

        for i in range(count):

            try:

                element = locators.nth(i)

                text = element.inner_text().strip()

                if not text:
                    text = element.get_attribute(
                        "aria-label"
                    )

                if text:

                    elements.append(
                        {
                            "index": len(elements) + 1,
                            "text": text,
                            "locator": element
                        }
                    )

            except:
                pass

        return elements