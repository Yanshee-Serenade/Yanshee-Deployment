# Yanshee-Deployment

部署 Yanshee 机器人运行 Yanshee::Serenade 项目的环境。

## 使用方式

在 Yanshee 2.8 测试过。你需要把 `YANSHEE_IP` 替换为自己的 Yanshee 机器人的 IP.

```
# Set Yanshee IP (Example)
export YANSHEE_IP=192.168.2.152

# Install setup and other scripts
rsync -chavz scripts $YANSHEE_IP:
ssh $YANSHEE_IP -t "sudo mv /opt/yanshee/setup /opt/yanshee/setup.backup && \
           sudo mv ~/scripts/setup /opt/yanshee/setup"
```

## 网络互联

如果使用 Tailscale，你需要在 Yanshee 机器人上安装 Tailscale 软件：（否则你将需要修改 `scripts/setup` 等处的 `ROS_IP`、`ROS_HOSTNAME` 和 `ROS_MASTER_URL`，来让机器人和 ROS1 Master 成功连接）

```
# Install Tailscale (change to latest version if you're happy to)
wget -O packages/tailscale.deb https://pkgs.tailscale.com/stable/raspbian/pool/tailscale_1.92.3_armhf.deb
rsync -chavz packages $YANSHEE_IP:
ssh $YANSHEE_IP -t "cd packages && sudo dpkg -i tailscale.deb"
```

接着你还需要在机器人上运行 `sudo tailscale login` 来登录你的 Tailnet. 请确保你的 Tailnet 中 `raspberrypi` 这个名字未被占用，因为机器人接入 Tailnet 后的默认 Hostname 是 `raspberrypi`.

你需要把运行 ROS1 Master 的机器也接入同一个 Tailnet，并且这个机器在你的 Tailnet 中的 Hostname 应该是 `orbslam3`.（如果你希望更换名字，那么你也需要更换 `scripts/setup` 等处的 `ROS_HOSTNAME` 和 `ROS_MASTER_URL`，否则将无法正常连接）

最后，你需要确保 Tailscale DNS 在两个机器上均生效。你可以在机器人上运行 `ping orbslam3`，在 ROS1 Master 机器上运行 `ping raspberrypi`，如果均可以 PING 通说明 Tailscale DNS 生效，若正确配置防火墙且 ROS1 Master 正常运行，那么机器人和 ROS1 Master 应该可以正常互联。（如果你不希望配置 Tailscale DNS，请记住你的 Tailnet 中两台机器的 IP，并且修改 `scripts/setup` 等处的 `ROS_IP`、`ROS_HOSTNAME` 和 `ROS_MASTER_URL`）