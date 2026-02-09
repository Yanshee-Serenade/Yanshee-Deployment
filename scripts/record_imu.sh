#!/bin/bash
# 录制指定时长的 bag 文件
# 使用: ./record_imu.sh <秒数> [输出文件名]

DURATION=${1:-300}  # 默认5分钟
OUTPUT=${2:-"imu_$(date +%Y%m%d_%H%M%S).bag"}

echo "开始录制 $DURATION 秒到 $OUTPUT"
timeout $DURATION rosbag record -O $OUTPUT /hal_gyro_report
echo "录制完成: $OUTPUT"
du -h $OUTPUT
