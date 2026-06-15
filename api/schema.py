from pydantic import BaseModel, Field


class LoanPredictionRequest(
    BaseModel
):

    Gender: str
    Married: str
    Dependents: str
    Education: str
    Self_Employed: str

    ApplicantIncome: float = Field(
        gt=0,
        description="Applicant income must be positive"
    )

    CoapplicantIncome: float = Field(
        ge=0
    )

    LoanAmount: float = Field(
        gt=0,
        le=1000,
        description="Loan amount out of range"
    )

    Loan_Amount_Term: float = Field(
        gt=0,
        le=600
    )

    Credit_History: float = Field(
        ge=0,
        le=1
    )

    Property_Area: str