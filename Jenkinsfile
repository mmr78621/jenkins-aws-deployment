pipeline {

    agent any

    environment {
        APP_NAME = 'jenkins-aws-demo'
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out application source code'
                checkout scm
            }
        }

        stage('Validate') {
            steps {
                echo 'Validating application files'

                sh '''
                    test -f app.py
                    test -f requirements.txt
                    test -f Dockerfile

                    echo "All required files exist"
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image'

                sh '''
                    docker build -t jenkins-aws-demo:latest .
                '''
            }
        }

        stage('Build Complete') {
            steps {
                echo 'Application successfully built!'
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check console logs.'
        }
    }
}