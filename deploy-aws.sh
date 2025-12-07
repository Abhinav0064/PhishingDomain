#!/bin/bash

# AWS EC2 Deployment Script for PhishingSecurity
# Run this script on your EC2 instance

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and dependencies
sudo apt install -y python3 python3-pip python3-venv nginx

# Create application directory
sudo mkdir -p /var/www/phishing-security
cd /var/www/phishing-security

# Clone your repository
sudo git clone https://github.com/AdilPasha2/Phishing-Domain.git .

# Create virtual environment
sudo python3 -m venv venv
sudo ./venv/bin/pip install -r requirements.txt

# Create systemd service
sudo tee /etc/systemd/system/phishing-security.service > /dev/null <<EOF
[Unit]
Description=Phishing Security Detection System
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/phishing-security
Environment="PATH=/var/www/phishing-security/venv/bin"
ExecStart=/var/www/phishing-security/venv/bin/gunicorn --bind 127.0.0.1:5000 app:app
Restart=always

[Install]
WantedBy=multi-user.target
EOF

# Configure Nginx
sudo tee /etc/nginx/sites-available/phishing-security > /dev/null <<EOF
server {
    listen 80;
    server_name your-domain.com;  # Replace with your domain

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
}
EOF

# Enable site
sudo ln -s /etc/nginx/sites-available/phishing-security /etc/nginx/sites-enabled/
sudo rm /etc/nginx/sites-enabled/default

# Set permissions
sudo chown -R www-data:www-data /var/www/phishing-security

# Start services
sudo systemctl daemon-reload
sudo systemctl start phishing-security
sudo systemctl enable phishing-security
sudo systemctl restart nginx

echo "Deployment completed! Your app should be running on port 80"