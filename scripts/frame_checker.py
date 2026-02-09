#!/usr/bin/env python
# -*- coding: utf-8 -*-

import rospy
import numpy as np
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

class FastFrameChecker:
    def __init__(self):
        self.bridge = CvBridge()
        self.prev_frame = None
        self.different_frames = 0
        self.total_frames = 0
        
        # 订阅图像
        rospy.Subscriber('/cv_camera/image_raw', Image, self.callback)
        print("开始检查帧差异...")
        print("发现5个不同的帧就停止")
        
    def callback(self, msg):
        try:
            # 转换为灰度图（更快）
            current = self.bridge.imgmsg_to_cv2(msg, "mono8")
            self.total_frames += 1
            
            if self.prev_frame is not None:
                # 计算绝对差异的平均值
                diff = np.abs(current.astype(np.float32) - self.prev_frame.astype(np.float32))
                mean_diff = np.mean(diff)
                
                # 简单的判断阈值
                if mean_diff > 1.0:  # 差异明显
                    self.different_frames += 1
                    print("帧 {}: 不同! (差异值: {:.2f})".format(self.total_frames, mean_diff))
                else:
                    print("帧 {}: 相似 (差异值: {:.2f})".format(self.total_frames, mean_diff))
                
                # 检查是否达到目标
                if self.different_frames >= 5:
                    print("\n✅ 成功检测到 {} 个不同的帧!".format(self.different_frames))
                    print("总处理帧数: {}".format(self.total_frames))
                    rospy.signal_shutdown("检测完成")
            
            # 保存当前帧供下次比较
            self.prev_frame = current
            
            # 安全限制：最多检查30帧
            if self.total_frames >= 30:
                print("\n⚠️  已检查30帧，只找到 {} 个不同的帧".format(self.different_frames))
                rospy.signal_shutdown("达到最大帧数")
                
        except Exception as e:
            print("错误: {}".format(e))
            rospy.signal_shutdown("发生错误")

if __name__ == '__main__':
    rospy.init_node('fast_frame_checker')
    checker = FastFrameChecker()
    rospy.spin()
    print("程序结束")