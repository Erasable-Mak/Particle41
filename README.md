# SimpleTimeService

A minimalist microservice that returns current timestamp and client IP address in JSON format.

## Project Structure


```bash

 
--> NO.1 : Application Development & Dockerization
### Prerequisites
- Docker installed locally
- Docker Hub account (or other container registry)

### Build and Run Locally
1.) Navigate to the app directory:
cd app

2.) Build the Docker image:
docker build -t simple-time-service .

3.) Run the container:
docker run -p 5000:5000 simple-time-service

4.) Test the service:
curl http://localhost:5000

Expected response:
{
  "timestamp": "2024-01-15T10:30:45.123456",
  "ip": "172.17.0.1",
  "server_hostname": "a1b2c3d4e5f6",
  "server_ip": "172.17.0.2"
}

5.) Push to Container Registry

a.) Tag your image
docker tag simple-time-service your-dockerhub-username/simple-time-service:latest

b.) Push to Docker Hub:
docker push your-dockerhub-username/simple-time-service:latest




--> No.2 : Terraform Infrastructure Deployment

Configure AWS authentication using one of these methods:

    a.) AWS CLI: Run aws configure and enter your credentials
    b.) Environment variables:
    export AWS_ACCESS_KEY_ID="your_access_key"
    export AWS_SECRET_ACCESS_KEY="your_secret_key"
    export AWS_REGION="us-east-1"


Deployment Steps

    a.) Navigate to the terraform directory:
    cd terraform

    b.) Initialize Terraform:
    terraform init

    c.) Review the deployment plan:
    terraform plan

    d.) Apply the infrastructure:
    terraform apply

    e.) After deployment, access your service using the ALB DNS name:
    curl http://$(terraform output -raw alb_dns_name)

Cleanup
   
    a.) To destroy the infrastructure:
    terraform destroy
