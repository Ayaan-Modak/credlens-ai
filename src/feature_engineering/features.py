import pandas as pd


def engineer_features(
    df: pd.DataFrame
) -> pd.DataFrame:

    df = df.copy()

    # Total income
    df["Total_Income"] = (
        df["ApplicantIncome"]
        + df["CoapplicantIncome"]
    )

    # EMI burden ratio
    df["EMI_Burden_Ratio"] = (
        df["LoanAmount"]
        / df["Total_Income"]
    )

    return df