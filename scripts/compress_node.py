#!/usr/bin/env python
# -*- coding: utf-8 -*-
# save as compress_node.py
import rospy
import cv2
from sensor_msgs.msg import Image, CompressedImage
from cv_bridge import CvBridge

class ImageCompressor:
    def __init__(self):
        rospy.init_node('image_compressor')
        
        self.bridge = CvBridge()
        
        # 获取参数，默认为90
        self.jpeg_quality = rospy.get_param('~jpeg_quality', 90)
        
        # 订阅原始图像主题
        self.sub = rospy.Subscriber('/cv_camera/image_raw', Image, self.callback, queue_size=1)
        
        # 发布压缩图像主题
        self.pub = rospy.Publisher('/cv_camera/image_compressed', CompressedImage, queue_size=10)
        
        rospy.loginfo("Image compressor started with quality: %d" % self.jpeg_quality)
        
    def callback(self, img_msg):
        try:
            # 转换为OpenCV图像
            cv_image = self.bridge.imgmsg_to_cv2(img_msg, "bgr8")
            
            # 创建压缩消息
            compressed_msg = CompressedImage()
            compressed_msg.header = img_msg.header
            compressed_msg.format = "jpeg"
            
            # 压缩图像
            encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), self.jpeg_quality]
            result, encoded_img = cv2.imencode('.jpg', cv_image, encode_param)
            
            if result:
                compressed_msg.data = encoded_img.tostring()
                # 发布压缩图像
                self.pub.publish(compressed_msg)
            else:
                rospy.logwarn("Image compression failed")
            
        except Exception as e:
            rospy.logerr("Compression error: %s" % str(e))
            
    def run(self):
        rospy.spin()

if __name__ == '__main__':
    try:
        node = ImageCompressor()
        node.run()
    except rospy.ROSInterruptException:
        pass