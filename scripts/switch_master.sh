#!/bin/bash

# 加载ROS环境
source /opt/ros/kinetic/setup.bash
source /opt/yanshee/setup.bash

# 切换master函数
switch_master() {
    local master_host=$1
    local ros_port=${2:-11311}
    
    export ROS_MASTER_URI="http://${master_host}:${ros_port}"
    
    # 如果是远程master，设置ROS_IP
    if [ "$master_host" != "localhost" ] && [ "$master_host" != "127.0.0.1" ]; then
        export ROS_IP=$(tailscale ip -4 2>/dev/null || hostname -I | awk '{print $1}')
    else
        export ROS_IP=$(hostname -I | awk '{print $1}')
    fi
    
    echo "已切换到: ROS_MASTER_URI=$ROS_MASTER_URI"
    echo "ROS_IP=$ROS_IP"
    
    # 测试连接
    echo -e "\n测试连接..."
    timeout 3 rostopic list 2>/dev/null
    if [ $? -eq 0 ]; then
        echo "✓ 连接成功"
    else
        echo "✗ 连接失败"
    fi
}

# 使用方法
case "$1" in
    remote)
        switch_master "orbslam3"
        ;;
    local)
        switch_master "localhost"
        ;;
    *)
        echo "使用方法: $0 {remote|local}"
        echo "  remote: 切换到远程master (orbslam3)"
        echo "  local:  切换到本地master"
        exit 1
        ;;
esac
