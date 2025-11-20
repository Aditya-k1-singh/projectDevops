data "aws_ami" "amazon_linux_2" {
  most_recent = true
  owners      = ["amazon"]
  filter {
    name   = "name"
    values = ["amzn2-ami-hvm-*-x86_64-gp2"]
  }
}

# fetch all subnets in the default VPC
data "aws_subnets" "default_vpc_subnets" {
  filter {
    name   = "vpc-id"
    values = [data.aws_vpc.default.id]
  }
}

locals {
  # pick first subnet id from the list (safe for single-AZ default VPCs)
  subnet_id = length(data.aws_subnets.default_vpc_subnets.ids) > 0 ? data.aws_subnets.default_vpc_subnets.ids[0] : ""
}

resource "aws_instance" "app" {
  ami                         = data.aws_ami.amazon_linux_2.id
  instance_type               = var.instance_type
  key_name                    = aws_key_pair.deployer.key_name
  vpc_security_group_ids      = [aws_security_group.instance_sg.id]
  subnet_id                   = local.subnet_id
  associate_public_ip_address = true

  tags = merge(var.tags, { Name = "logistic-system-instance" })

  user_data = <<-EOF
              #!/bin/bash
              yum update -y
              yum install -y nginx
              systemctl enable nginx
              systemctl start nginx
              echo "Hello from LogisticSystem" > /usr/share/nginx/html/index.html
              EOF
}
