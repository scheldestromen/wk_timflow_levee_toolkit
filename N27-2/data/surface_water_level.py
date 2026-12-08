# %% init
import hydropandas as hpd
import pandas as pd

PKL_PATH = r'g:\ProjectenWaterkeringen\Randvoorwaarden\Opgetreden waterstanden\\'

# %% voorbeeld
# stations = ['Yerseke', 'Stavenisse', 'Bergsediepsluis']
station = 'Yerseke'

oc = hpd.read_pickle(PKL_PATH + fr'python\oc_{station}_sinds2018.pkl')
o = oc.iloc[0].copy()
o.obs.index = o.obs.index.tz_localize(None)

df_obs = pd.read_pickle(fr'{PKL_PATH}python\df{station}.pkl')
df_obs.index = df_obs.index.tz_localize(None)

# Keep existing observations and the first incoming value for each new timestamp.
new_obs = df_obs.loc[~df_obs.index.duplicated() & ~
                     df_obs.index.isin(o.obs.index)]
combined = pd.concat([o.obs, new_obs.rename(
    o.obs.columns[0]).to_frame()]).sort_index()
o.obs = combined.__finalize__(o.obs)

# %%

local_folder = r'c:\temp\\'
path = local_folder + 'oc_sw_all_t.pkl'

oc_sw_all_t = hpd.read_pickle(path)

print('last line')

# %%

for index, row in oc_sw_all_t.iterrows():
    if index == 'HansweertSluis OS':
        continue
    print(index, row.obs.dropna().index[0], row.obs.dropna().index[-1])
    # in row.obs.dropna() check for duplicate timestamps
    if row.obs.dropna().index.duplicated().any():
        print(f"Duplicate timestamps found for {index}")
        # remove duplicate timestamps
        row.obs = row.obs.loc[~row.obs.index.duplicated()]
    row.obs.dropna().to_json(
        local_folder + f'{index}_x{row.obs.x}_y{row.obs.y}.json')
# %%
