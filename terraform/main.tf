terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

resource "aws_vpc" "main" {
  cidr_block = "10.20.0.0/16"

  tags = {
    Name = "compliance-lab-vpc"
  }
}

resource "aws_subnet" "application" {
  vpc_id            = aws_vpc.main.id
  cidr_block        = "10.20.1.0/24"
  availability_zone = var.availability_zone

  tags = {
    Name = "application-subnet"
  }
}

resource "aws_security_group" "application" {
  name   = "application-sg"
  vpc_id = aws_vpc.main.id

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.0.0/16"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_instance" "app01" {
  ami           = "ami-conceptual"
  instance_type = "t3.micro"

  subnet_id              = aws_subnet.application.id
  vpc_security_group_ids = [aws_security_group.application.id]

  tags = {
    Name = "app01"
    Role = "application"
  }
}

resource "aws_instance" "app02" {
  ami           = "ami-conceptual"
  instance_type = "t3.micro"

  subnet_id              = aws_subnet.application.id
  vpc_security_group_ids = [aws_security_group.application.id]

  tags = {
    Name = "app02"
    Role = "application"
  }
}

resource "aws_instance" "app03" {
  ami           = "ami-conceptual"
  instance_type = "t3.micro"

  subnet_id              = aws_subnet.application.id
  vpc_security_group_ids = [aws_security_group.application.id]

  tags = {
    Name = "app03"
    Role = "application"
  }
}