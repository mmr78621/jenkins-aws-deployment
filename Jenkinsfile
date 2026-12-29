
pipeline {

    agent any

    environment {
        AWS_DEFAULT_REGION = 'ap-south-1'
    }

    stages {

        stage('AWS Connectivity Test') {
            steps {

                withCredentials([
                    usernamePassword(
                        credentialsId: 'aws-lab-credentials',
                        usernameVariable: 'AWS_ACCESS_KEY_ID',
                        passwordVariable: 'AWS_SECRET_ACCESS_KEY'
                    )
                ]) {

                    sh '''
                        echo "Checking AWS connectivity..."

                        aws sts get-caller-identity
                    '''
                }
            }
        }
    }
}
