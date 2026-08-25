pipeline {

    agent any


    stages {


        stage('拉取代码') {

            steps {

                echo '代码拉取完成'

            }

        }


        stage('安装依赖') {

            steps {

                sh '''
                python3 -m venv .venv

                source .venv/bin/activate

                pip install -r requirements.txt
                '''

            }

        }


        stage('执行自动化测试') {

            steps {

                sh '''
                source .venv/bin/activate

                python main.py
                '''

            }

        }


    }


    post {

        always {

            echo '测试执行结束'

        }

    }

}