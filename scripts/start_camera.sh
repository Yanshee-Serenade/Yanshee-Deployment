#!/bin/bash

# 启动摄像机服务
curl -X POST http://localhost:9090/v1/visions/streams \
	  -H "Content-Type: application/json" \
	    -d '{"resolution":"640x480"}'

# 启动 tmux 会话，命名为 compress_session
tmux new-session -d -s compress_session

# 在 tmux 会话中执行命令
# 使用 send-keys 发送命令并按回车执行
tmux send-keys -t compress_session "source ~/scripts/switch_master.sh remote" C-m
tmux send-keys -t compress_session "source /opt/yanshee/setup.bash" C-m
tmux send-keys -t compress_session "python scripts/compress_node.py" C-m

# 附加到 tmux 会话，让用户可以看到输出
echo "正在附加到 tmux 会话..."
tmux attach -t compress_session