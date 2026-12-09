##WAP to test py-codes on CPU/GPU

import sys
import os
import math
import time 
import numpy as np
import pandas as pd
import time
from matplotlib import pyplot as plt 
from pathlib import Path
# import tensorflow as tf
# import torch

# sys.path.append("/home/nitr/Documents/test-code/my_lib/");
# from check_GPU import check_GPU


# gpus_status = check_GPU();
# if gpus_status == True:
#     device = 'cuda';
#     gpus = '/GPU:0';
#     print(f"GPU Accelerator: {device}; Device: {gpus}");

    

def main():
    f_dir = "/home/nitr/Documents/test-code/Datasets/";
    f_name = sys.argv[1];
    f_path = f_dir + f_name;
    data = pd.read_csv(f_path);
    X = data.to_numpy().tolist(); ##Convert dataframe to numpy array and then to list
    print(f"Data: {X}");

    nrow = len(X);
    print(f"No. of rows: {nrow}");

    
    f_name = f_name.replace("csv", "data"); ##Rename new file    
    f_path = f_dir + f_name; ##Clear the new file 
    fp = open(f_path, "w");
    fp.write("");
    fp.close();

    
    fp = open(f_path,"a"); ##Write to file
    for i in range(0, nrow):
        rec = X[i];
        ncol = len(rec);
        for j in range(0, ncol):
            fp.write(str(rec[j]));
            if j < ncol-1:
                fp.write(" ");
        fp.write("\n");
        
    fp.close();
    
    
    
    
if __name__ == "__main__":
    main();



