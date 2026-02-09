#!/bin/bash
# 验证 bag 文件内容
# 使用: ./check_bag.sh <bag文件>

BAG_FILE=$1
if [ -z "$BAG_FILE" ]; then
    echo "请指定bag文件"
    exit 1
fi

echo "========== BAG 信息 =========="
rosbag info $BAG_FILE | head -10

echo -e "\n========== 前3条消息 =========="
rostopic echo /hal_gyro_report -b $BAG_FILE -n 3
