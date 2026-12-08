import hydropandas as hpd
import logging
from pathlib import Path
import matplotlib.pyplot as plt

# fmt: off
import sys
# import c:\data\python\cloned\N27-2\data\prepare\prepare_func.py
sys.path.append(r'c:\data\python\cloned\N27-2\data\prepare')
import prepare_func as pf
# fmt: on


logging.basicConfig(level=logging.INFO)

folder_pkl = r'c:\data\python\cloned\N27-2\data\prepare\intermediate\\'
folder_json = str(Path(__file__).resolve().parent / 'json')

path_pkl = folder_pkl + \
    'oc_excel_OS_dp0712_1080_Nr069_2007-2007_B207L_1-2016_metainfo_skiprows4-2018-2021.pkl'

oc = hpd.read_pickle(path_pkl)
logging.info(f"Observation data loaded from pickle, {len(oc)} entries.")

# make new colum 'region', split index by _, take first part
oc['region_script'] = oc.index.str.split('_').str[0]

# make new column 'dp_script', split index by _, take second part. Remove dp and convert - to decimal sign
oc['dp_script'] = oc.index.str.split(
    '_').str[1].str.replace('dp', '').str.replace('-', '.')

# make new column 'position_script', split index by _, take third part
oc['position_script'] = oc.index.str.split('_').str[2]

fig, ax = plt.subplots(1, figsize=(15, 6))
for index, row in oc.iterrows():
    row.obs.gwl_mnap.plot(
        ax=ax,
        label=index
    )
plt.show()

# export to json
pf.export_oc_to_json(oc, folder_json + '\\', export_prefix='N27-2_')

print('last line')
