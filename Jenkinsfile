pipeline {
    agent {
        docker {
            image 'python:3.10'
            args '-u root'
        }
    }

    stages {

        stage('Clone Repository') {
            steps {
                git 'https://github.com/RAKESH-564/Test-Framework.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                python -m venv venv
                . venv/bin/activate
                pip install --upgrade pip
                pip install -r requirements.txt
                '''
            }
        }

        stage('Start Docker Compose') {
            steps {
                sh '''
                cd docker
                docker compose up -d
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                . venv/bin/activate
                pytest tests
                '''
            }
        }

        stage('Stop Containers') {
            steps {
                sh '''
                cd docker
                docker compose down
                '''
            }
        }
    }
}