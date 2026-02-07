import csv 


def read_metadata(file_path:str="data/sales_metadata.csv"):
    try:
        with open(file=file_path, mode="r", newline="") as file:
            rows = csv.reader(file)
            header = next(rows)

            dtypes_dict = {}
            viz_types_dict = {}

            for row in rows:
                col_name, data_type , viz_type = row
                dtypes_dict[col_name] = data_type
                viz_types_dict[col_name] = viz_type
            return dtypes_dict , viz_types_dict
    except FileNotFoundError:
        print(f"{file_path} not found")
    except Exception:
        print("Something went wrong")


# dtypes_dict , viz_types_dict = read_metadata()
# print(viz_types_dict)


def read_csv_file(file_path = "data/sales.csv", dtypes:dict = None):
    if dtypes is None:
        dtypes , _ = read_metadata()

    data_dict = {}

    data_type_map = {"int": int,
                     "float": float, 
                     "string": str}
    try:
        with open(file=file_path, mode="r", newline="") as file:
            rows = csv.reader(file)
            header = next(file)
            header = [col_name.strip() for col_name in header.split(",")]
            for row in rows:
                for col_idx , col_name in enumerate(header):
                    if col_name not in data_dict:
                        if row[col_idx] != "":
                            val = data_type_map[dtypes[col_name]](row[col_idx])
                        else:
                            val = None
                        data_dict[col_name] = [val]
                    else:
                        if row[col_idx] != "":
                            val = data_type_map[dtypes[col_name]](row[col_idx])
                        else:
                            val = None
                        data_dict[col_name].append(val)
            return data_dict
    except FileNotFoundError:
        print(f"{file_path} not found :(")
    except Exception:
        print("Something went wrong")


# data_dict = read_csv_file()


def write_file(file_path:str = "out.csv", data:dict=None):
    if data is None:
        dtypes, _ = read_metadata()
        data = read_csv_file(dtypes=dtypes)
    
    with open(file=file_path, mode="w", newline="") as file:
        write = csv.writer(file)
        write.writerow(list(data.keys()))
        write.writerows(list(zip(*data.values())))
# write_file()


