###############################
# EC2 for Puppet Server
###############################
resource "aws_instance" "puppet_server" {
  ami                    = "ami-0e001c9271cf7f3b9"   # Ubuntu 22.04 LTS (us-east-1)
  instance_type          = "t3.micro"
  key_name               = aws_key_pair.deployer.key_name
  vpc_security_group_ids = [aws_security_group.devops_sg.id]
  associate_public_ip_address = true

  tags = {
    Name    = "puppet-server"
    Project = "LogisticSystem"
  }

  user_data = <<-EOF
              #!/bin/bash
              apt update -y
              apt install -y wget
              wget https://apt.puppet.com/puppet7-release-jammy.deb
              dpkg -i puppet7-release-jammy.deb
              apt update -y
              apt install -y puppetserver
              systemctl enable puppetserver
              systemctl start puppetserver
            EOF
}

###############################
# EC2 for Nagios Server
###############################
resource "aws_instance" "nagios_server" {
  ami                    = "ami-0e001c9271cf7f3b9"   # Ubuntu 22.04 LTS
  instance_type          = "t3.micro"
  key_name               = aws_key_pair.deployer.key_name
  vpc_security_group_ids = [aws_security_group.devops_sg.id]
  associate_public_ip_address = true

  tags = {
    Name    = "nagios-server"
    Project = "LogisticSystem"
  }

  user_data = <<-EOF
              #!/bin/bash
              apt update -y
              apt install -y apache2 php wget unzip build-essential
              # Nagios install will be manual or puppet-managed
              EOF
}

###############################
# Security Group for DevOps servers
###############################
resource "aws_security_group" "devops_sg" {
  name        = "devops-sg"
  description = "Security group for Puppet, Nagios and App Nodes"
  vpc_id      = data.aws_vpc.default.id

  # SSH (22)
  ingress {
    description = "SSH"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = [var.ssh_cidr]
  }

  # Puppet Server (8140)
  ingress {
    description = "Puppet master"
    from_port   = 8140
    to_port     = 8140
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # Nagios Web UI (80)
  ingress {
    description = "Nagios Web UI"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # NRPE (5666)
  ingress {
    description = "NRPE Monitoring"
    from_port   = 5666
    to_port     = 5666
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]    # You can restrict later
  }

  # All outbound
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Project = "LogisticSystem"
  }
}

###############################
# Outputs
###############################
output "puppet_server_ip" {
  value = aws_instance.puppet_server.public_ip
}

output "nagios_server_ip" {
  value = aws_instance.nagios_server.public_ip
}
