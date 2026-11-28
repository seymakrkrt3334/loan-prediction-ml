import numpy as np
def engineer(frame):
    x=frame.copy()
    if {'ApplicantIncome','CoapplicantIncome'}.issubset(x):
        x['TotalIncome']=x['ApplicantIncome']+x['CoapplicantIncome']
        if 'LoanAmount' in x:
            x['LoanToIncomeRaw']=x['LoanAmount']/x['TotalIncome'].where(x['TotalIncome']>0)
    return x.replace([np.inf,-np.inf],np.nan)
