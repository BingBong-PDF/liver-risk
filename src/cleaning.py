import pandas as pd

def build_sample(demo_path, bmx_path, lux_path, bio_path, cbc_path):
    #1 load files
    demo = pd.read_sas(demo_path, format='xport', encoding='infer')
    bmx = pd.read_sas(bmx_path, format='xport', encoding='infer')
    lux = pd.read_sas(lux_path, format='xport', encoding='infer')
    bio = pd.read_sas(bio_path, format='xport', encoding='infer')
    cbc = pd.read_sas(cbc_path, format='xport', encoding='infer')

    # 2. Inner merge demographics, liver and body measures
    demo_with_lux = demo.merge(lux, on='SEQN', how='inner')
    stats = demo_with_lux.merge(bmx, on='SEQN', how='inner')

    # 3. Keep complete scans, then ages 20+
    complete = stats[stats['LUAXSTAT'] == 1]
    complete_adults = complete[complete['RIDAGEYR'] >= 20]

    # 4. Left merge the two blood files
    adults_blood = complete_adults.merge(bio, on='SEQN', how='left')
    adults_blood = adults_blood.merge(cbc, on='SEQN', how='left')

    # 5. Create both labels
    adults_blood['fatty_liver'] = (adults_blood['LUXCAPM'] > 300).astype(int)
    adults_blood['fatty_liver'] = adults_blood['fatty_liver'].where(adults_blood['LUXCAPM'].notna())
    adults_blood['fibrosis'] = (adults_blood['LUXSMED'] > 8).astype(int)

    return adults_blood