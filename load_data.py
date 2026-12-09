##Author: panthadeep.b Time: 23:13 IST, 26.Nov.26
##WAP to test Load Data file where all points have identical #columns 
## Load dataset with even/uneven dimensions/pt.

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
    f_dir = "./";
    f_name = sys.argv[1];
    f_path = f_dir+f_name;

    fp = open(f_path, "r"); ##Find the no. of rows in datafile
    data = pd.DataFrame(fp);
    nrow = len(data); 
    print(f"#Rows: {nrow}");
    fp.close();



    data_matrix = []; ##Load dataset 
    fp = open(f_path, "r")
    for i in range(0, nrow):
        line = fp.readline();
        rec = [float(j) for j in line.split()];
        data_matrix.insert(i, rec); ##Insert to data-matrix
    fp.close()
    #print(f"The file read is: {data_matrix}");



    ##Display data-matrix
    for i in range(0, nrow):
        print(f"{i}) {data_matrix[i]}", end=" ");
        print("\n");
    print(f"File: '{f_name}' loaded successfully!; #Records: {nrow}");
 

    
    
    
if __name__ == "__main__":
    main();
