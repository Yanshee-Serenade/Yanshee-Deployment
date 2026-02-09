#!/usr/bin/env python
# -*- coding: utf-8 -*-

import rospy
import time
import sys
from ubt_msgs.srv import gyro_read

class GyroDataReader:
    def __init__(self):
        rospy.init_node('gyro_data_reader', anonymous=True)
        
        # 等待服务可用
        rospy.wait_for_service('/hal_gyro_read')
        self.gyro_service = rospy.ServiceProxy('/hal_gyro_read', gyro_read)
        
        self.last_data = None
        self.data_count = 0
        self.start_time = time.time()
        
    def data_to_tuple(self, response):
        """将响应数据转换为可比较的元组"""
        return (
            tuple(response.accel_data),
            tuple(response.gyro_data),
            tuple(response.compass_data),
            tuple(response.euler_data)
        )
    
    def print_data(self, response, frequency):
        """打印数据"""
        print("\n" + "="*60)
        print("数据 #{}, 频率: {:.2f} Hz".format(self.data_count, frequency))
        print("-"*60)
        print("加速度数据: [{:.6f}, {:.6f}, {:.6f}]".format(
            response.accel_data[0], response.accel_data[1], response.accel_data[2]))
        print("陀螺仪数据: [{:.6f}, {:.6f}, {:.6f}]".format(
            response.gyro_data[0], response.gyro_data[1], response.gyro_data[2]))
        print("指南针数据: [{:.6f}, {:.6f}, {:.6f}]".format(
            response.compass_data[0], response.compass_data[1], response.compass_data[2]))
        print("欧拉角数据: [{:.6f}, {:.6f}, {:.6f}]".format(
            response.euler_data[0], response.euler_data[1], response.euler_data[2]))
        print("="*60)
    
    def run(self):
        print("开始读取/hal_gyro_read服务...")
        print("去重模式: 只显示与上次不同的数据")
        print("按Ctrl+C停止")
        
        try:
            while not rospy.is_shutdown():
                try:
                    # 调用服务
                    response = self.gyro_service("")
                    
                    # 转换为可比较的格式
                    current_data = self.data_to_tuple(response)
                    
                    # 检查数据是否不同
                    if self.last_data is None or current_data != self.last_data:
                        self.last_data = current_data
                        self.data_count += 1
                        
                        # 计算频率
                        current_time = time.time()
                        elapsed_time = current_time - self.start_time
                        frequency = self.data_count / elapsed_time if elapsed_time > 0 else 0
                        
                        # 打印数据
                        self.print_data(response, frequency)
                    else:
                        # 数据相同，跳过
                        continue
                        
                except rospy.ServiceException as e:
                    print("服务调用失败: {}".format(e))
                    time.sleep(0.1)
                    
                except Exception as e:
                    print("发生错误: {}".format(e))
                    time.sleep(0.1)
                    
        except KeyboardInterrupt:
            print("\n\n程序被用户中断")
            if self.data_count > 0:
                total_time = time.time() - self.start_time
                avg_frequency = self.data_count / total_time
                print("\n统计信息:")
                print("总有效数据点数: {}".format(self.data_count))
                print("总运行时间: {:.2f} 秒".format(total_time))
                print("平均频率: {:.2f} Hz".format(avg_frequency))

if __name__ == '__main__':
    reader = GyroDataReader()
    reader.run()