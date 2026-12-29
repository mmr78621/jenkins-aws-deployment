
# Jenkins AWS Deployment

A beginner DevOps project demonstrating an automated CI/CD pipeline using Jenkins, GitHub and AWS.

## Project Components

- GitHub: Source code management
- Jenkins: CI/CD automation
- Python Flask: Sample web application
- Docker: Application containerization
- AWS EC2: Application deployment

## Application

A simple Flask application exposing:

- `/` - Application information
- `/health` - Health check endpoint

## Objective

Build an automated deployment pipeline that fetches application code from GitHub, builds a Docker image and deploys the application to AWS EC2.

--
Testing automatic Jenkins deployment