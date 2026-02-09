#!/bin/bash

# 检查当前ROS环境
echo "=== 当前ROS配置 ==="
echo "ROS_MASTER_URI: ${ROS_MASTER_URI:-未设置}"
echo "ROS_IP: ${ROS_IP:-未设置}"
echo ""

# 检查master是否可达
if [ -n "$ROS_MASTER_URI" ]; then
    master_host=$(echo $ROS_MASTER_URI | sed 's|http://||' | cut -d: -f1)
    master_port=$(echo $ROS_MASTER_URI | sed 's|http://||' | cut -d: -f2)
    
    echo "尝试连接: ${master_host}:${master_port}"
    
    # 检查端口
    if timeout 2 bash -c "cat < /dev/null > /dev/tcp/${master_host}/${master_port}" 2>/dev/null; then
        echo "✓ ROS Master可达"
        
        # 尝试获取master信息
        echo -e "\n尝试获取ROS Master信息:"
        timeout 5 rostopic list 2>/dev/null | head -5
        if [ $? -eq 0 ]; then
            echo "✓ 成功连接到ROS Master"
            echo -e "\n当前运行的节点:"
            rosnode list 2>/dev/null
        fi
    else
        echo "✗ 无法连接到ROS Master"
    fi
fi

# 检查网络连接
echo -e "\n=== 网络连接检查 ==="
echo "检查orbslam3连接:"
ping -c 2 orbslam3 2>/dev/null && echo "✓ orbslam3可达" || echo "✗ orbslam3不可达"

echo -e "\n检查本地master:"
ping -c 2 localhost 2>/dev/null && echo "✓ localhost可达" || echo "✗ localhost不可达"
