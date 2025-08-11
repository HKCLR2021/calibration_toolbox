import numpy as np
import glob
from utils_calib_two_camera import calib_two_camera_3d 


data_dir = "../Test_hkclrcamera/250730_twocamera/realsense_1920" #拍摄的棋盘图片所在目录
rgb_image_names = sorted(glob.glob(f'{data_dir}/*.png'))
if len(rgb_image_names)==0:
    print("Could not find image files!")

data_dir = "../Test_hkclrcamera/250730_twocamera/hkclr" #拍摄的棋盘图片+点云所在目录
grey_image_names = sorted(glob.glob(f'{data_dir}/*.png'))
pc_file_names = sorted(glob.glob(f'{data_dir}/*.ply'))
if len(grey_image_names)==0:
    print("Could not find image files!")
elif len(pc_file_names)==0:
    print("Could not find point cloud files!")

## ---------------------------------------------------NOTE to update the parameters-------------------------------------------------------
# 棋盘格规格参数，长度单位m
grid_length = 0.015
grid_wh_num = [11, 8]
pc_unit="m"
cameraMatrix_realsense_1920_17w3 = np.array([[1367.76, 0., 965.7], 
                                            [0., 1366.54, 525.255],
                                            [0., 0., 1.]])    

# paras: rgb_image_names, grey_image_names, pc_file_names, grid_wh_num, grid_length, rgb_intrinsics, pc_unit
result = calib_two_camera_3d(rgb_image_names, grey_image_names, pc_file_names, grid_wh_num, grid_length, cameraMatrix_realsense_1920_17w3, pc_unit)
  

