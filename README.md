# liver-risk
Predicting fatty liver and liver fibrosis from routine health measurements, using NHANES data and compared against the FIB-4 score.

## Data

This project uses public data from the US National Health and Nutrition
Examination Survey (NHANES), 2017–March 2020 pre-pandemic cycle.

| File | Contents | Documentation |
|---|---|---|
| P_DEMO | Demographics (age, sex, ethnicity) | [P_DEMO docs](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_DEMO.xpt) |
| P_BMX | Body measures (BMI, waist) | [P_BMX docs](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_BMX.xpt) |
| P_LUX | Liver elastography (stiffness, CAP) | [P_LUX docs](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_LUX.htm) |

Raw data files are not included in this repo. Download them from the
[NHANES 2017–March 2020 data page](https://wwwn.cdc.gov/nchs/nhanes/) and place them in `data/`.