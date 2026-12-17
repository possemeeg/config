# Docker
curl -fsSL https://download.docker.com/linux/ubuntu/gpg > docker-pub.key
gpg --no-default-keyring --keyring ./docker-pub.gpg --import docker-pub.key
sudo cp docker-pub.gpg /etc/apt/trusted.gpg.d/

sudo add-apt-repository "deb [arch=amd64] https://download.docker.com/linux/ubuntu focal stable"

# Groups
sudo groupadd docker
sudo usermod -aG docker $USER
newgrp docker

# Test Docker
docker run hello-world


