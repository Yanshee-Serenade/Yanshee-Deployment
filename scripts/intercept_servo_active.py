#!/usr/bin/env python
# -*- coding: utf-8 -*-
# 最简拦截服务脚本

import rospy
from ubt_msgs.srv import servo_active

def handle_request(req):
    # 直接打印接收到的字符串
    print("=" * 50)
    print("收到服务调用!")
    print("原始数据长度: %d 字节" % len(req.buf))
    
    # 显示十六进制
    print("十六进制: %s" % req.buf.encode('hex'))
    
    # 显示ASCII字符（可打印的显示，不可打印的显示为.）
    ascii_view = ""
    for c in req.buf:
        if 32 <= ord(c) < 127:  # 可打印字符
            ascii_view += c
        else:
            ascii_view += "."
    print("ASCII视图: %s" % ascii_view)
    
    # 显示原始repr
    print("repr表示: %s" % repr(req.buf))
    
    # 始终返回成功
    return "OK", 0

if __name__ == '__main__':
    rospy.init_node('service_interceptor')
    
    # 直接覆盖服务
    service = rospy.Service('/hal_servo_active', servo_active, handle_request)
    
    print("服务拦截器已启动!")
    print("等待对 /hal_servo_active 的调用...")
    print("按 Ctrl+C 停止")
    
    rospy.spin()