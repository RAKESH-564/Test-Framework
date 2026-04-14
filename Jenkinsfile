pipeline {
    agent any

    stages {

        stage('Clone Repository') {
            steps {
                git 'https://github.com/RAKESH-564/Test-Framework.git'
            }
        }

        stage('Start Selenium Grid') {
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
                docker run --rm \
                -v $PWD:/workspace \
                -w /workspace \
                python:3.10 bash -c "
                pip install -r requirements.txt
                pytest tests
                "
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

    post {
        always {
            echo 'Pipeline Execution Completed'
        }
    }
}
