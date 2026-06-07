pipeline {
  agent any
  environment {
    IMAGE_NAME = 'distributed-api-gateway'
  }
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Install') {
      steps { sh 'python -m pip install --upgrade pip && pip install -r requirements.txt' }
    }
    stage('Lint') { steps { sh 'ruff check app tests' } }
    stage('Test') { steps { sh 'coverage run -m pytest && coverage report --fail-under=75' } }
    stage('Security') { steps { sh 'bandit -r app -x tests' } }
    stage('Docker Build') { steps { sh 'docker build -t $IMAGE_NAME:latest .' } }
  }
}
