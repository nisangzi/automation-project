pipeline {
    agent any
    stages {
        stage('拉取代码') {
            steps {
                // ️ 请替换为你的真实 Git 仓库地址和 credentialsId
                git branch: 'main', url: 'https://github.com/你的用户名/你的仓库.git', credentialsId: '你的凭证ID'
            }
        }
        stage('安装依赖') {
            steps {
                bat 'pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple'
            }
        }
        stage('执行测试') {
            steps {
                // ⚠️ 建议写 Python 的绝对路径，防止 Jenkins 找不到环境变量
                bat 'F:\\python\\python.exe test_system.py'
            }
        }
    }
}