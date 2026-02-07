from file_handler import *
import numpy as np


def compute_statistics(col:list):

    stats_dict = {"mean": None,
                  "std": None,
                  "min": None,
                  "max": None,
                  "q25": None,
                  "q75": None}
    clean_col = [num for num in col if not num is None]
    if clean_col and isinstance(clean_col[0], (int, float)):
        mean = np.mean(clean_col, axis=0)
        std = np.std(clean_col, axis=0)
        min = np.min(clean_col, axis=0)
        max = np.max(clean_col, axis=0)
        q25 = np.percentile(clean_col, 25)
        q75 = np.percentile(clean_col, 75)
        stats_dict["mean"] = mean
        stats_dict["std"] = std
        stats_dict["min"] = min
        stats_dict["max"] = max
        stats_dict["q25"] = q25
        stats_dict["q75"] = q75
        return stats_dict        
    else:
        return stats_dict
dtypes , _ = read_metadata()
data = read_csv_file(dtypes=dtypes)
col = [1, 2, 5, 7, 2, 4, None]



def correlation_matrix(data:dict, dtypes:dict, columns:list):

    numerical_data = []
    for col_name in columns:
        if dtypes.get(col_name) in ['int', 'float']:
            clean_col = [x if x is not None else np.nan for x in data[col_name]]
            numerical_data.append(clean_col)
    
    if len(numerical_data) < 2:
        return np.array([])
    
    data_array = np.array(numerical_data)
    return np.corrcoef(data_array)



def normalize_column(col:list):
    if not col:
        return col
    
    clean_col = [x for x in col if x is not None]
    if not clean_col or not isinstance(clean_col[0], (int, float)):
        return col
    
    col_array = np.array(col, dtype=float)
    min_val = np.nanmin(col_array)
    max_val = np.nanmax(col_array)
    
    if max_val == min_val:
        return col
    
    normalized = []
    for val in col:
        if val is None:
            normalized.append(None)
        else:
            normalized.append((val - min_val) / (max_val - min_val))
    return normalized



def detect_outliers(col:list):

    q25 = compute_statistics(col)["q25"]
    q75 = compute_statistics(col)["q75"]
    IQR = q75 - q25

    col = np.array(col, dtype=float)

    mask_notNone = ~(col == None)

    print(q25, q75, IQR)

    mask = np.zeros_like(col, dtype=bool)

    mask[mask_notNone] = (
        (col[mask_notNone] < q25 - 1.5 * IQR) |
        (col[mask_notNone] > q75 + 1.5 * IQR)
    )

    outliers = col[mask]
    return outliers




def get_frequency_table(col:list):
    freq_dict = {}
    if col and isinstance(col[0], str):
        for elem in col:
            freq_dict[elem] = freq_dict.get(elem, 0) + 1
        freq_dict = dict(sorted(freq_dict.items(), key=lambda item: item[1], reverse=True))
        return freq_dict
    else:
        return freq_dict











