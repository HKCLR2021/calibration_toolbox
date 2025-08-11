import numpy as np
import glob
from scipy.spatial.transform import Rotation as Rot
from utils_calib_hand_in_eye import cal_hand_in_eye_2d


data_dir = "../Test_hkclrcamera/250702_hand_in_eye/realsense" #拍摄的棋盘图片所在目录
image_names = sorted(glob.glob(f'{data_dir}/*.jpg'))
if len(image_names)==0:
    print("Could not find image files!")

## Read array from a text file xyz + quat (xyzw), 7d array
end_to_base_quat = []
with open(data_dir + "/JointStateSteps.txt", "r") as file:
    for i in range(len(image_names)):
        line = file.readline()
        array = [float(x) for x in line.split(",")]
        end_to_base_quat.append(array)
end_to_base_quat = np.array(end_to_base_quat)

## ---------------------------------------------------NOTE to update the parameters-------------------------------------------------------
## 棋盘格规格参数，长度单位m
grid_length = 0.015
grid_wh_num = [11, 8]
camera_intrinsics = np.array([[903.60217285,   0.,         654.60754395],
                            [  0.,         903.8994751,  360.66268921],
                            [  0.,          0.,           1.       ]])

result = cal_hand_in_eye_2d(image_names, grid_wh_num, grid_length, camera_intrinsics, end_to_base_quat)