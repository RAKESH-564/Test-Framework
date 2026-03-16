pipeline {
    agent any

    stages {

        stage('Checkout Code') {
            steps {
                git 'https://github.com/RAKESH-564/Test-Framework.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                python3 -m venv myenv
                source myenv/bin/activate
                pip install -r requirements.txt
                '''
            }
        }

        stage('Start Docker Compose') {
            steps {
                sh '''
                cd docker
                docker-compose up -d
                '''
            }
        }

        stage('Run Pytest Automation') {
            steps {
                sh '''
                source myenv/bin/activate
                pytest tests --alluredir=allure-results
                '''
            }
        }

        stage('Generate Reports') {
            steps {
                sh '''
                allure generate allure-results -o reports --clean
                '''
            }
        }

        stage('Archive Reports') {
            steps {
                archiveArtifacts artifacts: 'reports/**', fingerprint: true
            }
        }

        stage('Stop Containers') {
            steps {
                sh '''
                cd docker
                docker-compose down
                '''
            }
        }
    }
}