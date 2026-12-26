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

Raw data files are not included in this repo. 

## Setup

Raw data files are not included in this repo. To run the notebooks:

1. Create 2 folders: 'data/raw/' and 'data/processed/'
2. Download the files from the
[NHANES 2017–March 2020 data page](https://wwwn.cdc.gov/nchs/nhanes/) and place them in `data/`.
3. Run the notebooks in order, starting with `01_load_merge_audit.ipynb`.

## Sample

| Step | Participants | Dropped | Reason |
|---|---|---|---|
| Demographics | 15,560 | | |
| Examined (body measures) | 14,300 | 1,260 | Interviewed only |
| Liver record | 10,409 | 3,891 | Under 12, not eligible for the liver exam |
| Complete liver scan | 9,023 | 1,386 | Scan not complete (`LUAXSTAT` 2 to 4) |
| **Aged 20+ (analysis sample)** | **7,396** | 1,627 | Aged 12 to 19 |

Of the analysis sample, 6,879 adults (93.0%) have all the inputs needed for FIB-4.