#!/usr/bin/env python
# -*- coding: utf-8 -*-
# fast_hardware_compressor.py
import rospy
import time
from sensor_msgs.msg import CompressedImage
from picamera import PiCamera

class FastHardwareCompressor:
    def __init__(self):
        rospy.init_node('fast_hardware_compressor')
        
        self.width = 640
        self.height = 480
        self.fps = 30
        self.quality = rospy.get_param('~jpeg_quality', 80)
        
        self.pub = rospy.Publisher('/cv_camera/image_compressed', CompressedImage, queue_size=1)
        
        self.camera = PiCamera()
        self.camera.resolution = (self.width, self.height)
        self.camera.framerate = self.fps
        
        # Warm up camera
        time.sleep(2.0)
        
        rospy.loginfo("Fast compressor started: %dx%d @ %dHz" % (self.width, self.height, self.fps))

    def write(self, buf):
        """
        Callback method for picamera. 
        The camera calls this directly with the encoded buffer.
        """
        if rospy.is_shutdown():
            self.camera.stop_recording()
            return

        # Direct construction of the ROS message
        msg = CompressedImage()
        msg.header.stamp = rospy.Time.now()
        msg.header.frame_id = "cv_camera"
        msg.format = "jpeg"
        msg.data = buf # No stream.getvalue() copy!
        
        self.pub.publish(msg)

    def run(self):
        # We pass 'self' as the output. picamera will look for a .write() method
        # format='mjpeg' is often slightly faster internally than repeated 'jpeg' captures
        self.camera.start_recording(self, format='mjpeg', quality=self.quality)
        
        # Keep the main thread alive while the camera thread calls .write()
        rospy.spin()
        
        self.camera.stop_recording()
        self.camera.close()

if __name__ == '__main__':
    try:
        node = FastHardwareCompressor()
        node.run()
    except rospy.ROSInterruptException:
        pass
