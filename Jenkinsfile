
pipeline {

    agent any

    environment {
        EC2_HOST = '65.0.178.17'
    }

    stages {

        stage('Test EC2 SSH Connection') {
            steps {

                withCredentials([
                    sshUserPrivateKey(
                        credentialsId: 'ec2-deployment-key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )
                ]) {

                    sh '''
                        echo "Connecting to EC2..."

                        ssh -i "$SSH_KEY" \
                            -o StrictHostKeyChecking=accept-new \
                            "$SSH_USER@$EC2_HOST" \
                            "hostname && docker --version"

                        echo "EC2 SSH connection successful!"
                    '''
                }
            }
        }
    }
}
