pipeline {
    agent any

    parameters {
        string(
            name: 'SAAS_IMAGE',
            defaultValue: 'zhihuitong:local',
            description: '被测 SaaS 镜像。远程 Jenkins 请填写镜像仓库地址和版本标签。'
        )
        string(
            name: 'SAAS_ENV_CREDENTIALS_ID',
            defaultValue: 'saas-ci-env',
            description: 'Jenkins Secret File 凭据 ID，内容为 SaaS 测试环境变量。'
        )
    }

    environment {
        SAAS_BASE_URL = 'http://127.0.0.1:8080'
        APP_CONTAINER = "zhihuitong-ci-${BUILD_NUMBER}"
        PIP_DISABLE_PIP_VERSION_CHECK = '1'
    }

    tools {
        allure 'allure'
    }

    options {
        skipDefaultCheckout(true)
        timestamps()
    }

    stages {
        stage('拉取代码') {
            steps {
                checkout scm
            }
        }

        stage('准备被测镜像') {
            steps {
                sh '''
                set -eu
                if ! docker image inspect "$SAAS_IMAGE" >/dev/null 2>&1; then
                    docker pull "$SAAS_IMAGE"
                fi
                docker image inspect "$SAAS_IMAGE" --format '使用镜像: {{.RepoTags}}'
                '''
            }
        }

        stage('启动被测容器') {
            steps {
                script {
                    withCredentials([
                        file(credentialsId: params.SAAS_ENV_CREDENTIALS_ID, variable: 'SAAS_ENV_FILE')
                    ]) {
                        sh '''
                        set -eu
                        docker rm -f "$APP_CONTAINER" >/dev/null 2>&1 || true
                        docker run -d \
                            --name "$APP_CONTAINER" \
                            --add-host host.docker.internal:host-gateway \
                            --env-file "$SAAS_ENV_FILE" \
                            -p 8080:8081 \
                            -p 18080:80 \
                            "$SAAS_IMAGE"
                        '''
                    }
                }
            }
        }

        stage('等待服务健康') {
            steps {
                sh '''
                set -eu
                healthy=0
                for i in $(seq 1 60); do
                    if curl --fail --silent http://127.0.0.1:8080/actuator/health >/tmp/saas-health.json; then
                        cat /tmp/saas-health.json
                        healthy=1
                        break
                    fi
                    echo "等待 SaaS 服务启动（$i/60）..."
                    sleep 2
                done

                if [ "$healthy" -ne 1 ]; then
                    docker logs --tail=200 "$APP_CONTAINER" || true
                    exit 1
                fi
                '''
            }
        }

        stage('安装测试依赖') {
            steps {
                sh '''
                set -eu
                rm -rf .venv
                python3 -m venv .venv
                . .venv/bin/activate
                python -m pip install --upgrade pip
                python -m pip install -r requirements.txt
                python -m pip list
                '''
            }
        }

        stage('检查 Allure 工具') {
            steps {
                sh '''
                set -eu
                command -v allure
                allure --version
                '''
            }
        }

        stage('执行自动化测试') {
            steps {
                sh '''
                set -eu
                export SAAS_BASE_URL="$SAAS_BASE_URL"
                . .venv/bin/activate
                python main.py
                '''
            }
        }
    }

    post {
        always {
            allure([
                includeProperties: false,
                jdk: '',
                properties: [],
                reportBuildPolicy: 'ALWAYS',
                results: [[path: 'allure-results']]
            ])
            archiveArtifacts(
                artifacts: 'allure-results/**,allure-report/**',
                allowEmptyArchive: true
            )
            sh '''
            docker logs --tail=200 "$APP_CONTAINER" || true
            docker rm -f "$APP_CONTAINER" >/dev/null 2>&1 || true
            rm -f /tmp/saas-health.json || true
            '''
            echo 'SaaS 被测容器已清理，测试执行结束'
        }
    }
}
