# liver-risk
Predicting fatty liver and liver fibrosis from routine health measurements, using NHANES data and compared against the FIB-4 score.

## Results

WIP. These baselines show how well fibrosis can be found without
machine learning, and are the scores the model has to beat.

| Method | Accuracy (%) | Precision (%) | Recall (%) |
|---|---|---|---|
| No fibrosis for everyone | 90.1 | 0.0 | 0.0 |
| FIB-4 ≥ 1.3 | 70.5 | 15.4 | 43.6 |
| FIB-4 > 2.67 | 89.2 | 37.1 | 12.1 |

Measured on 6,879 adults from the 2017–March 2020 cycle. Fibrosis means liver
stiffness above 8 kPa.

## Notebooks

| Notebook | What it does |
|---|---|
| `01_load_merge_audit` | Merges the raw files and checks who is in the sample |
| `02_filter_labels_explore` | Filters adults, creates labels, explores the data |
| `02b_prepare_2021_2023` | Builds the test set with the same steps |
| `03_baselines` | Scores the no-fibrosis rule and FIB-4 |

## Data

This project uses public data from the US National Health and Nutrition
Examination Survey (NHANES). The 2017–March 2020 cycle is used for training, and
the August 2021–August 2023 cycle for testing.

| Contents | 2017–March 2020 (train) | 2021–2023 (test) |
|---|---|---|
| Demographics (age, sex, ethnicity) | [P_DEMO](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_DEMO.htm) | [DEMO_L](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DEMO_L.htm) |
| Body measures (BMI, waist) | [P_BMX](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_BMX.htm) | [BMX_L](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/BMX_L.htm) |
| Liver elastography (stiffness, CAP) | [P_LUX](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_LUX.htm) | [LUX_L](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/LUX_L.htm) |
| Biochemistry (AST, ALT) | [P_BIOPRO](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_BIOPRO.htm) | [BIOPRO_L](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/BIOPRO_L.htm) |
| Complete blood count (platelets) | [P_CBC](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_CBC.htm) | [CBC_L](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/CBC_L.htm) |

Each link opens the file's documentation. Raw data files are not included in this
repo; see [Setup](#setup) for how to download them.

## Setup

To run the notebooks:

1. Install the packages: `pip install -r requirements.txt`
2. Create 3 folders: `data/raw/2017_2020/`, `data/raw/2021_2023/` and `data/processed/`.
3. Download the files listed above from the NHANES website into the matching
   `raw` folder.
4. Run the notebooks in order, starting with `01_load_merge_audit.ipynb`.

## Sample
How the training sample (2017–March 2020) was selected:

| Step | Participants | Dropped | Reason |
|---|---|---|---|
| Demographics | 15,560 | | |
| Examined (body measures) | 14,300 | 1,260 | Interviewed only |
| Liver record | 10,409 | 3,891 | Under 12, not eligible for the liver exam |
| Complete liver scan | 9,023 | 1,386 | Scan not complete (`LUAXSTAT` 2 to 4) |
| **Aged 20+ (analysis sample)** | **7,396** | 1,627 | Aged 12 to 19 |

Of the analysis sample, 6,879 adults (93.0%) have all the inputs needed for FIB-4. The same filters give 5,277 adults for the 2021–2023 test set, of whom 4,741 (89.8%) have all the FIB-4 inputs.