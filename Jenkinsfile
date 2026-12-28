
pipeline {

    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out GitHub repository'
                checkout scm
            }
        }

        stage('Validate') {
            steps {
                echo 'Validating application files'

                sh '''
                    test -f app/app.py
                    test -f requirements.txt
                    test -f Dockerfile

                    echo "All application files exist!"
                '''
            }
        }

        stage('Build Preparation') {
            steps {
                echo 'Application is ready for Docker build'
                sh 'git rev-parse --short HEAD'
            }
        }
    }

    post {
        success {
            echo 'CI pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check console output.'
        }
    }
}
