from file_handler import *
from analyzer import *

class Dataset:
    def __init__(self, data:dict , dtypes:dict,viz_types:dict):
        self.data = data
        self.dtypes = dtypes
        self.viz_types = viz_types
    


    @classmethod
    def read_csv(cls, data_path="data/sales.csv", metadata_path="data/sales_metadata.csv"):
        dtypes_dict , viz_types_dict = read_metadata(metadata_path)        
        data_dict = read_csv_file(file_path=data_path, dtypes=dtypes_dict)
        return cls(data_dict, dtypes_dict, viz_types_dict)
    


    def get_shape(self):
        data_dict = self.data
        num_columns = len(data_dict.keys())
        num_rows = len(list(data_dict.values())[0])
        return num_rows, num_columns
    

    def analyze(self, output_path:str = "data/analysis.csv"):
        with open(file=output_path, mode="w", newline="") as file:
            header = ["col_name", "dtype", "mean", "std", "min", "max", "unique_vals"]
            write = csv.writer(file)
            write.writerow(header)
            for col_name , col_lst in self.data.items():
                mean = compute_statistics(col_lst)["mean"]
                std = compute_statistics(col_lst)["std"]
                min = compute_statistics(col_lst)["min"]
                max = compute_statistics(col_lst)["max"]
                if self.dtypes[col_name] in ("int", "float"):
                    unique_vals = ""
                else:
                    unique_vals = str(list(get_frequency_table(col_lst).keys()))
                write.writerow([col_name, self.dtypes[col_name], mean, std, min, max, unique_vals])






    

