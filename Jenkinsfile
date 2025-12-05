pipeline {
    agent any

    stages {
        stage('Check PATH') {
            steps {
                bat 'echo %PATH%'
            }
        }

        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/ayas-git/text-pipeline.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install --upgrade pip'
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Run Script') {
            steps {
                bat 'python app.py'
            }
        }
    }
}
