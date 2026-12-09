##WAP to pre-process the 'csv' files and convert to a normal file without comma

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
    f_path = f_dir + f_name;
    data = pd.read_csv(f_path);
    X = data.to_numpy().tolist(); ##Convert dataframe to numpy array and then to list
    #print(f"Data: {X}");

    nrow, ncol = data.shape;
    nrow = len(X);
    print(f"No. of rows x columns: {nrow} x {ncol}");

    
    f_name = f_name.replace("csv", "data"); ##Rename new file    
    f_path = f_dir + f_name; ##Clear the new file 
    fp = open(f_path, "w");
    fp.write("");
    fp.close();

    
    print(f"Writing file...: '{f_name}'");
    fp = open(f_path,"a"); ##Write to file
    for i in range(0, nrow):
        rec = X[i]; ##X is a list of lists; rec is a list of values in the i-th row 
        ##rec.pop(); ##Remove last value (non-numeric) from the list (or comment)
        fp.write(f"{rec} ");
        fp.write("\n");
        
    fp.close();

    
    os.system('nano ' + f_path); ##Open the new file  
    
    
    
    
    
if __name__ == "__main__":
    main();



