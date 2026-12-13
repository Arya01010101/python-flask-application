
pipeline {

    agent {
        label 'windows-local-agent'
    }

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }

    environment {
        PYTHON_HOME = 'E:\\tools\\Python311'
        PLAYWRIGHT_BROWSERS_PATH = 'E:\\jenkins-agent\\playwright-browsers'
    }

    stages {

        stage('Prepare Workspace') {
            steps {
                deleteDir()
                echo 'Workspace prepared.'
            }
        }

        stage('Checkout Application Revision') {
            steps {
                dir('app-repo') {
                    checkout scm
                }

                echo 'Application revision checked out.'
            }
        }

        stage('Checkout Trusted Evaluator') {
            steps {
                dir('evaluator-repo') {
                    git(
                        branch: 'main',
                        credentialsId: 'github-readonly',
                        url: 'https://github.com/Arya01010101/python-application-evaluator.git'
                    )
                }
            }
        }

        stage('Verify Git Revisions') {
            steps {
                bat '''
                    @echo off

                    echo ===== APPLICATION COMMIT =====

                    git -C app-repo rev-parse HEAD

                    echo ===== EVALUATOR COMMIT =====

                    git -C evaluator-repo rev-parse HEAD
                '''
            }
        }

        stage('Create Python Environments') {
            steps {
                bat '''
                    @echo off

                    "%PYTHON_HOME%\\python.exe" -m venv "%WORKSPACE%\\app-repo\\.venv"
                    if errorlevel 1 exit /b 1

                    "%PYTHON_HOME%\\python.exe" -m venv "%WORKSPACE%\\evaluator-repo\\.venv"
                    if errorlevel 1 exit /b 1

                    echo Both Python environments created.
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '''
                    @echo off

                    echo ===== APPLICATION DEPENDENCIES =====

                    "%WORKSPACE%\\app-repo\\.venv\\Scripts\\python.exe" -m pip install --no-cache-dir -r "%WORKSPACE%\\app-repo\\requirements.txt"

                    if errorlevel 1 exit /b 1

                    echo ===== EVALUATOR DEPENDENCIES =====

                    "%WORKSPACE%\\evaluator-repo\\.venv\\Scripts\\python.exe" -m pip install --no-cache-dir -r "%WORKSPACE%\\evaluator-repo\\requirements.txt"

                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Install Chromium') {
            steps {
                bat '''
                    @echo off

                    if not exist "%PLAYWRIGHT_BROWSERS_PATH%" (
                        mkdir "%PLAYWRIGHT_BROWSERS_PATH%"
                    )

                    "%WORKSPACE%\\evaluator-repo\\.venv\\Scripts\\python.exe" -m playwright install chromium

                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Run Automated Evaluation') {
            steps {

                withEnv([
                    "PORTAL_APP_DIR=${env.WORKSPACE}\\app-repo",
                    "PORTAL_APP_PYTHON=${env.WORKSPACE}\\app-repo\\.venv\\Scripts\\python.exe",
                    "PORTAL_APP_HOST=127.0.0.1",
                    "PORTAL_APP_PORT=5001",
                    "PORTAL_STARTUP_TIMEOUT=30"
                ]) {

                    bat '''
                        @echo off

                        "%WORKSPACE%\\evaluator-repo\\.venv\\Scripts\\python.exe" "%WORKSPACE%\\evaluator-repo\\run_evaluation.py"

                        if errorlevel 1 exit /b 1
                    '''
                }
            }
        }
    }

    post {

        always {

            echo 'Publishing test results and reports.'

            junit(
                testResults: 'evaluator-repo/reports/junit.xml',
                allowEmptyResults: true
            )

            archiveArtifacts(
                artifacts: 'evaluator-repo/reports/**/*',
                allowEmptyArchive: true
            )
        }

        success {
            echo 'Employee Portal evaluation PASSED.'
        }

        failure {
            echo 'Employee Portal evaluation FAILED.'
        }

        cleanup {
            echo 'Evaluation pipeline finished.'
        }
    }
}
