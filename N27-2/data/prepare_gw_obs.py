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

# save to json
pf.export_oc_to_json(oc, folder_json + '\\', export_prefix='N27-2_')

if 0:

    # make new colum 'region', split index by _, take first part
    # oc['region_script'] = oc.index.str.split('_').str[0]
    # oc = oc.add_meta_to_df('region_script')
    all_rows = []
    for index, row in oc.iterrows():
        row['region_script'] = index.split('_')[0]
        row['dp_script'] = index.split(
            '_')[1].replace('dp', '').replace('-', '.')
        row['position_script'] = index.split('_')[2]

        o = hpd.GroundwaterObs(row.obs)

        all_rows.append(o)

    oc_new = hpd.ObsCollection(all_rows)

    META_DATA_KEYS = [
        "region",
        "dp",
        "position",
        "position_short",
        "ref_distance",
        "distance_to_ref",
        "filter_letter",
        "tube_bottom",
        "traject",
        "timeseries_id",
        "in_analysis",
        "remark_obs",
        "raai_plot",
        "plot_dp",
        "plot_x",
        "region_script",
        "dp_script",
        "position_script"
    ]

    for key in META_DATA_KEYS:
        oc_new = oc_new.add_meta_to_df(key)

    if 0:
        fig, ax = plt.subplots(1, figsize=(15, 6))
        for index, row in oc_new.iterrows():
            row.obs.gwl_mnap.plot(
                ax=ax,
                label=index
            )
        plt.show()

    if 1:
        # export to json
        pf.export_oc_to_json(oc_new, folder_json + '\\',
                             export_prefix='N27-2_')

print('last line')
