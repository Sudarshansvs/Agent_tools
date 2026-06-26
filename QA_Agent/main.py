import yaml

from browser import Browser
from llm import AgentLLM
from ui_agent import UIAgent
from validator import Validator
from reporter import save


browser = Browser()

llm = AgentLLM()

agent = UIAgent(
    browser,
    llm
)

validator = Validator(
    browser,
    llm
)

results = {}

with open("config.yaml") as f:

    config = yaml.safe_load(f)

try:

    browser.goto(
        config["url"]
    )

    for checkpoint in (
        config["checkpoints"]
    ):

        print(
            f"\nCheckpoint: "
            f"{checkpoint}"
        )

        action_success = (
            agent.click_for_goal(
                checkpoint
            )
        )

        if not action_success:

            results[
                checkpoint
            ] = "FAIL"

            continue

        status = (
            validator.validate(
                checkpoint
            )
        )

        results[
            checkpoint
        ] = status

        if status == "FAIL":

            browser.screenshot(
                checkpoint.replace(
                    " ",
                    "_"
                )
            )

finally:

    save(results)

    browser.close()