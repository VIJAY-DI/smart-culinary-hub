pipeline {
    agent any
    
    environment {
        // Change 'sravan00774' to your actual Docker Hub username if needed
        DOCKER_REGISTRY_USER = 'sravan00774'
        APPLICATION_NAME     = 'smart-culinary-hub'
        IMAGE_TAG            = "${BUILD_NUMBER}"
    }
    
    stages {
        stage('Repository Synchronization') {
            steps {
                // Pulls down the fresh codebase updates straight from your source control registry
                git branch: 'main', url: 'https://github.com/sravan00774/smart-culinary-hub.git'
            }
        }
        
        stage('Automated Infrastructure Build') {
            steps {
                echo "Compiling Container Blueprints for version ${IMAGE_TAG}..."
                // Automates building your image layer matrix identical to your local docker build execution
                sh "docker build -t ${DOCKER_REGISTRY_USER}/${APPLICATION_NAME}:${IMAGE_TAG} ."
                sh "docker tag ${DOCKER_REGISTRY_USER}/${APPLICATION_NAME}:${IMAGE_TAG} ${DOCKER_REGISTRY_USER}/${APPLICATION_NAME}:latest"
            }
        }
        
        stage('Registry Delivery Integration') {
            steps {
                // Securely logs into Docker Hub and pushes the compiled production image artifacts
                withCredentials([usernamePassword(credentialsId: 'docker-hub-login-token', 
                                                 usernameVariable: 'REGISTRY_ID', 
                                                 passwordVariable: 'REGISTRY_PASSWORD')]) {
                    
                    sh "echo ${REGISTRY_PASSWORD} | docker login -u ${REGISTRY_ID} --password-stdin"
                    sh "docker push ${DOCKER_REGISTRY_USER}/${APPLICATION_NAME}:${IMAGE_TAG}"
                    sh "docker push ${DOCKER_REGISTRY_USER}/${APPLICATION_NAME}:latest"
                }
                echo "DevOps automated pipeline successfully processed all stages!"
            }
        }
    }
}