import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from file_handler import *
from analyzer import *
import os


def plot_histogram(col:list, column_name, output_path:str="plots/histogram.png"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.grid()
    plt.hist(col,edgecolor="black", bins=20)
    plt.xlabel(column_name)
    plt.ylabel("Frequency")
    plt.title(f"{column_name} Distribution", fontweight="bold")
    plt.savefig(output_path)
    plt.show()





def plot_bar_chart(frequency_dict:dict= None, column_name:str="", output_path:str="plots/bar_chart.png"):
    plt.title(f"Frequency of {column_name}", fontweight="bold")
    if len(frequency_dict) <= 5:
        bars = plt.bar(list(frequency_dict.keys()), list(frequency_dict.values()))
        for bar in bars:
            plt.text(bar.get_x() + bar.get_width() /2, bar.get_height(), f"{bar.get_height()}", va="bottom", ha="center")
        plt.xlabel(f"{column_name}")
        plt.ylabel("Count")
        plt.savefig(output_path)
        plt.show()
    else:
        bars = plt.barh(list(frequency_dict.keys()), list(frequency_dict.values()))
        for bar in bars:
            plt.text(bar.get_width(), bar.get_height() /2 +  bar.get_y(), f"{bar.get_width()}", va="bottom", ha="left")
        plt.ylabel(f"{column_name}")
        plt.xlabel("Count")
        plt.savefig(output_path)
        plt.show()






def plot_boxplot(data_dict:dict, output_path:str="plots/box_plot_comparison.png"):
    for key in data_dict:
        data_dict[key] = [np.nan if v is None else v for v in data_dict[key]]
    data = []
    labels = []

    for col_name, col_lst in data_dict.items():
        if isinstance(col_lst[0], (int, float)):
            data.append(col_lst)
            labels.append(col_name)

    plt.figure()
    plt.boxplot(data, tick_labels=labels)
    plt.title("Boxplot Comparison")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.show()


            
            