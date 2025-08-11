import numpy as np
import glob
import os
from scipy.spatial.transform import Rotation as Rot
# from utils_calib_hand_in_eye import cal_hand_in_eye_2d
from libs.calibration_solver import calibrate_handeye_2d, calibrate_handeye_3d

def test_calibrate_handeye_3d(data_dir):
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
            end_to_base_quat.append(array)
    end_to_base_quat = np.array(end_to_base_quat)

    ## ---------------------------------------------------NOTE to update the parameters-------------------------------------------------------
    ## 棋盘格规格参数，长度单位m
    grid_length = 0.007
    grid_wh_num = [11, 8]
    camera_intrinsics = np.array([[903.60217285,   0.,         654.60754395],
                                [  0.,         903.8994751,  360.66268921],
                                [  0.,          0.,           1.       ]])
    pc_unit="m" ## check the point cloud file use "m" or "mm" as point coordinate unit

    result = calibrate_handeye_3d(image_names, pc_file_names, grid_wh_num, grid_length, end_to_base_quat, pc_unit)

def test_calibrate_handeye_2d(data_dir):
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

    result = calibrate_handeye_2d(image_names, grid_wh_num, grid_length, camera_intrinsics, end_to_base_quat)

if __name__ == "__main__":
    root_path = os.path.abspath(os.path.join(os.getcwd(), os.pardir))
    # import ipdb; ipdb.set_trace()
    test_calibrate_handeye_3d(data_dir=root_path+"/calibration_data/250704_hand_eye/hkclr")
    test_calibrate_handeye_2d(data_dir=root_path+"/calibration_data/10-45-03/handeye")