pipeline {

    agent any

    stages {

        stage('Build') {
            steps {
                sh 'docker build -t securedev-app .'
            }
        }

        stage('Test') {
            steps {
                sh 'python -m pytest'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                docker stop securedev-app || true
                docker rm securedev-app || true

                docker run -d \
                --name securedev-app \
                -p 5000:5000 \
                securedev-app
                '''
            }
        }
    }
}