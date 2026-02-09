#!/usr/bin/env python
# -*- coding: utf-8 -*-
# 拦截 /hal_servo_clear 服务

import rospy
from ubt_msgs.srv import servo_clear

def handle_request(req):
    print("=" * 50)
    print("收到舵机清除请求!")
    print("舵机ID: %d" % req.id)
    
    # 显示详细信息
    print("ID十进制: %d" % req.id)
    print("ID十六进制: 0x%02x" % req.id)
    print("ID二进制: %s" % bin(req.id & 0xff))
    
    # 特殊ID判断
    if req.id == 0:
        print("操作: 清除所有舵机")
    elif req.id > 0:
        print("操作: 清除舵机ID=%d" % req.id)
    elif req.id < 0:
        print("操作: 清除特定错误状态 (负值ID)")
    
    # 返回成功
    return 0

if __name__ == '__main__':
    rospy.init_node('servo_clear_interceptor')
    
    # 直接覆盖服务
    service = rospy.Service('/hal_servo_clear', servo_clear, handle_request)
    
    print("舵机清除服务拦截器已启动!")
    print("等待对 /hal_servo_clear 的调用...")
    print("按 Ctrl+C 停止")
    print("")
    print("测试命令:")
    print("  rosservice call /hal_servo_clear 0    # 清除所有舵机")
    print("  rosservice call /hal_servo_clear 17   # 清除舵机17")
    print("  rosservice call /hal_servo_clear -1   # 清除错误状态")
    
    rospy.spin()