
pipeline {

    agent any

    environment {
        APP_NAME = 'jenkins-aws-demo'
        EC2_HOST = '65.0.178.17'
        EC2_USER = 'ec2-user'
        DEPLOY_DIR = '/home/ec2-user/jenkins-aws-demo'
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Fetching application from GitHub'
                checkout scm
            }
        }

        stage('Validate Application') {
            steps {
                sh '''
                    test -f app/app.py
                    test -f Dockerfile
                    test -f requirements.txt

                    echo "Application files validated"
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                      -t ${APP_NAME}:${IMAGE_TAG} \
                      .
                '''
            }
        }

        stage('Prepare EC2') {
            steps {

                withCredentials([
                    sshUserPrivateKey(
                        credentialsId: 'ec2-deployment-key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )
                ]) {

                    sh '''
                        ssh -i "$SSH_KEY" \
                          -o StrictHostKeyChecking=accept-new \
                          "$SSH_USER@$EC2_HOST" \
                          "mkdir -p ${DEPLOY_DIR}"
                    '''
                }
            }
        }

        stage('Copy Files to EC2') {
            steps {

                withCredentials([
                    sshUserPrivateKey(
                        credentialsId: 'ec2-deployment-key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )
                ]) {

                    sh '''
                        scp -i "$SSH_KEY" \
                          -o StrictHostKeyChecking=accept-new \
                          -r app Dockerfile requirements.txt \
                          "$SSH_USER@$EC2_HOST:$DEPLOY_DIR/"
                    '''
                }
            }
        }

        
        stage('Deploy Application') {
            steps {
                withCredentials([
                    sshUserPrivateKey(
                        credentialsId: 'ec2-deployment-key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )
                ]) {
                    sh '''
                        ssh -i "$SSH_KEY" \
                        -o StrictHostKeyChecking=accept-new \
                        "$SSH_USER@$EC2_HOST" \
                        "set -e;
                        cd ${DEPLOY_DIR};

                        echo 'Building application image...';
                        docker build -t ${APP_NAME}:${IMAGE_TAG} .;

                        docker stop ${APP_NAME} 2>/dev/null || true;
                        docker rm ${APP_NAME} 2>/dev/null || true;

                        echo 'Starting new application...';
                        docker run -d \
                            --name ${APP_NAME} \
                            --restart unless-stopped \
                            -p 80:5000 \
                            ${APP_NAME}:${IMAGE_TAG};

                        echo 'Deployment commands completed.'"
                    '''
                }
            }
        }


        stage('Verify Deployment') {
            steps {

                sh '''
                    echo "Checking application health..."

                    for i in $(seq 1 15); do

                        if curl -fsS \
                          http://${EC2_HOST}/health; then

                            echo "Application deployment successful!"
                            exit 0
                        fi

                        sleep 2
                    done

                    echo "Application health check failed"
                    exit 1
                '''
            }
        }
    }

    post {

        success {
            echo 'Deployment completed successfully!'
            echo 'Application: http://65.0.178.17'
        }

        failure {
            echo 'Deployment failed. Check Jenkins Console Output.'
        }
    }
}
