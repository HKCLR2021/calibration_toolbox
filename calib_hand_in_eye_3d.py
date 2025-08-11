import numpy as np
import glob
from scipy.spatial.transform import Rotation as Rot
from utils_calib_hand_in_eye import cal_hand_in_eye_3d


data_dir = "../Test_hkclrcamera/250723_hand_in_eye/mech" #拍摄的棋盘图片所在目录
image_names = sorted(glob.glob(f'{data_dir}/*.png'))
pc_file_names = sorted(glob.glob(f'{data_dir}/*.ply'))
if len(image_names)==0:
    print("Could not find image files!")
elif len(pc_file_names)==0:
    print("Could not find point cloud files!")

## Read array from a text file xyz + quat (xyzw), 7d array
end_to_base_quat = []
with open(data_dir + "/jointstates.txt", "r") as file:
    for i in range(len(image_names)):
        line = file.readline()
        array = [float(x) for x in line.split(",")]
        ## NOTE: cnc aubo  general xyz+ quat(xyzw) no need to process array
        quat = Rot.from_euler('xyz', array[3:], degrees=True).as_quat()
        array[3:] = quat[:3]
        array = np.append(array, quat[3])
        
        end_to_base_quat.append(array)
end_to_base_quat = np.array(end_to_base_quat)

## ---------------------------------------------------NOTE to update the parameters-------------------------------------------------------
## 棋盘格规格参数，长度单位m
grid_length = 0.006
grid_wh_num = [11, 8]
pc_unit="mm"

result = cal_hand_in_eye_3d(image_names, pc_file_names, grid_wh_num, grid_length, end_to_base_quat, pc_unit)