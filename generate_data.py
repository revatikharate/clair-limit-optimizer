import numpy as np
import pandas as pd


np.random.seed(42)

number_of_users = 1000

data = pd.DataFrame(
    {
        "user_id": range(1, number_of_users + 1),
        "monthly_income": np.random.randint(
            1800,
            8000,
            number_of_users,
        ),
        "tenure_months": np.random.randint(
            1,
            36,
            number_of_users,
        ),
        "current_limit": np.random.choice(
            [50, 75, 100, 125, 150, 200],
            number_of_users,
        ),
        "repayment_score": np.random.randint(
            50,
            101,
            number_of_users,
        ),
        "advances_taken": np.random.randint(
            0,
            20,
            number_of_users,
        ),
        "missed_repayments": np.random.choice(
            [0, 1, 2, 3],
            number_of_users,
            p=[0.72, 0.18, 0.07, 0.03],
        ),
    }
)

data["retained_30d"] = (
    (data["repayment_score"] >= 75)
    & (data["advances_taken"] >= 2)
).astype(int)

data.to_csv(
    "users.csv",
    index=False,
)

print("Created users.csv with 1,000 synthetic users.")