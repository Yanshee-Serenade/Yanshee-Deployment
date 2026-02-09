#!/bin/bash
# 动态预览 /hal_gyro_report 数据，清屏并格式化显示

rostopic echo /hal_gyro_report | while read line; do
    if [[ "$line" == "---" ]]; then
        # 清屏并显示最新数据
        clear
        echo "========== IMU 实时数据 =========="
        echo "$accel_line"
        echo "$gyro_line"
        echo "$euler_line"
        echo "=================================="
    elif [[ "$line" =~ "accel_data:" ]]; then
        accel_line="加速度: $line"
    elif [[ "$line" =~ "gyro_data:" ]]; then
        gyro_line="陀螺仪: $line"
    elif [[ "$line" =~ "euler_data:" ]]; then
        euler_line="欧拉角: $line"
    fi
done
