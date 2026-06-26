import os
import pandas as pd
from datetime import datetime


CSV = "reports/results.csv"


def save(results):

    row = {
        "timestamp": datetime.now()
    }

    row.update(results)

    df = pd.DataFrame([row])

    if os.path.exists(CSV):

        df.to_csv(
            CSV,
            mode="a",
            header=False,
            index=False
        )

    else:

        df.to_csv(
            CSV,
            index=False
        )