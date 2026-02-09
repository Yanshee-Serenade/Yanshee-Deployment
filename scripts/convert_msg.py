#!/usr/bin/env python3
import rospy
import rosbag
from sensor_msgs.msg import Imu
from geometry_msgs.msg import Quaternion, Vector3
from std_msgs.msg import Header
import math

def convert_bag(input_bag_path, output_bag_path):
    """
    将原始IMU数据转换为ROS标准IMU消息格式
    
    坐标系转换规则：
    原始坐标系：左-后-上 (LBH)，欧拉角为面向轴指向方向顺时针旋转
    加速度计：右-前-下 (RFD)
    ROS标准坐标系：前-左-上 (FLU)
    """
    
    # 打开输入输出bag文件
    input_bag = rosbag.Bag(input_bag_path, 'r')
    output_bag = rosbag.Bag(output_bag_path, 'w')
    
    # 常量定义
    G_TO_M_PER_S2 = 9.80665  # 1g = 9.80665 m/s²
    DEG_TO_RAD = math.pi / 180.0  # 度到弧度的转换
    
    msg_count = 0
    
    for topic, msg, t in input_bag.read_messages(topics=['/hal_gyro_report']):
        # 创建新的IMU消息
        imu_msg = Imu()
        
        # 设置header
        imu_msg.header = Header()
        imu_msg.header.stamp = t
        imu_msg.header.frame_id = "imu_link"
        
        # ==================== 加速度转换 (RFD -> FLU) ====================
        # 原始加速度计数据 (右-前-下 RFD): x=右, y=前, z=下
        # ROS标准坐标系 (前-左-上 FLU): x=前, y=左, z=上
        # 转换关系: FLU_x = RFD_y (前)
        #          FLU_y = -RFD_x (左)
        #          FLU_z = -RFD_z (上)
        
        imu_msg.linear_acceleration = Vector3(
            x=msg.accel_data[1] * G_TO_M_PER_S2,   # 前
            y=-msg.accel_data[0] * G_TO_M_PER_S2,  # 左
            z=-msg.accel_data[2] * G_TO_M_PER_S2   # 上
        )
        
        # ==================== 角速度转换 (LBH -> FLU) ====================
        # 原始陀螺仪数据 (左-后-上 LBH): x=左, y=后, z=上
        # ROS标准坐标系 (前-左-上 FLU): x=前, y=左, z=上
        # 转换关系: FLU_x = -LBH_y (前 = -后)
        #          FLU_y = LBH_x (左)
        #          FLU_z = LBH_z (上)
        
        imu_msg.angular_velocity = Vector3(
            x=-msg.gyro_data[1] * DEG_TO_RAD,  # 前 = -后
            y=msg.gyro_data[0] * DEG_TO_RAD,   # 左
            z=msg.gyro_data[2] * DEG_TO_RAD    # 上
        )
        
        # ==================== 方向设置 ====================
        # 对于allan_variance_ros分析，方向信息不是必需的
        # 设置为单位四元数，并将协方差第一个元素设为-1表示方向估计不可用
        imu_msg.orientation = Quaternion(0, 0, 0, 1)
        
        # ==================== 协方差矩阵 ====================
        # 设置为全0，表示协方差未知（符合allan_variance_ros要求）
        imu_msg.orientation_covariance = [0.0] * 9
        imu_msg.orientation_covariance[0] = -1  # 表示方向估计不可用
        imu_msg.angular_velocity_covariance = [0.0] * 9
        imu_msg.linear_acceleration_covariance = [0.0] * 9
        
        # ==================== 写入输出bag ====================
        output_bag.write('/imu/data', imu_msg, t)
        
        msg_count += 1
        if msg_count % 10000 == 0:
            rospy.loginfo(f"已处理 {msg_count} 条消息")
    
    # 关闭bag文件
    input_bag.close()
    output_bag.close()
    
    rospy.loginfo(f"转换完成！共处理 {msg_count} 条消息")
    rospy.loginfo(f"输入文件: {input_bag_path}")
    rospy.loginfo(f"输出文件: {output_bag_path}")

def main():
    rospy.init_node('imu_bag_converter', anonymous=True)
    
    # 输入输出文件路径
    input_bag_path = 'imu_20260104_235817.bag'
    output_bag_path = 'imu_converted.bag'
    
    try:
        convert_bag(input_bag_path, output_bag_path)
    except Exception as e:
        rospy.logerr(f"转换过程中发生错误: {e}")

if __name__ == '__main__':
    main()
