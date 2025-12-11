aws_region       = "us-east-1"
project_name     = "simple-time-service"
environment      = "dev"
availability_zones = ["us-east-1a", "us-east-1b"]
container_image  = "your-dockerhub-username/simple-time-service:latest"
desired_count    = 2