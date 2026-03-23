#!/bin/bash

SERVER="YOUR_SERVER_IP"
API="http://$SERVER:8000"

echo "Registering..."

RESPONSE=$(curl -s -X POST $API/register)

DEVICE_ID=$(echo $RESPONSE | jq -r '.device_id')
PORT=$(echo $RESPONSE | jq -r '.port')

echo "Port assigned: $PORT"

# SSH key
ssh-keygen -t rsa -N "" -f ~/.ssh/id_rsa <<< y

# Copy key
ssh-copy-id -p 2222 tunnel@$SERVER

# Create service
sudo bash -c "cat > /etc/systemd/system/reverse-ssh.service" <<EOL
[Unit]
Description=Reverse SSH Tunnel

[Service]
ExecStart=/usr/bin/ssh -N -R $PORT:localhost:22 tunnel@$SERVER -p 2222
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
EOL

sudo systemctl daemon-reload
sudo systemctl enable reverse-ssh
sudo systemctl start reverse-ssh