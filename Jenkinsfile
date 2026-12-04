pipeline {
  agent any
  stages {
    stage('Install') {
      steps {
        sh '''
          python3 -m venv .venv
          . .venv/bin/activate
          pip install -r requirements.txt
        '''
      }
    }
    stage('Risk Score') {
      steps {
        sh '''
          . .venv/bin/activate
          git fetch origin main:refs/remotes/origin/main
          python ml/generate_history.py
          python ml/train.py
          python ml/predict_risk.py origin/main
          python ml/flaky.py
        '''
        script {
          env.RISK = readFile('risk_level.txt').trim()
          echo "Predicted build risk level: ${env.RISK}"
        }
      }
    }
    stage('Lint and Test') {
      parallel {
        stage('Lint') {
          steps {
            sh '''
              . .venv/bin/activate
              flake8 app tests --max-line-length 100
            '''
          }
        }
        stage('Test') {
          steps {
            sh '''
              . .venv/bin/activate
              if [ "$RISK" = "LOW" ]; then
                python -m pytest tests -m core -v
              else
                python -m pytest tests -v
              fi
            '''
          }
        }
      }
    }
    stage('Performance Gate') {
      when {
        expression { return env.CHANGE_ID != null && env.CHANGE_ID.trim() != '' }
      }
      steps {
        sh '''
          . .venv/bin/activate
          git checkout origin/main -- app
          python -m perf.measure perf/baseline.json
          git checkout HEAD -- app
          python -m perf.measure perf/current.json
          python perf/perf_gate.py
        '''
      }
    }
  }
  post {
    failure {
      sh '''
        echo "=== Risk Report (risk_comment.md) ==="
        if [ -f risk_comment.md ]; then
          cat risk_comment.md
        else
          echo "risk_comment.md not found."
        fi
        echo "=== Quarantine List (quarantine.txt) ==="
        if [ -f quarantine.txt ]; then
          cat quarantine.txt
        else
          echo "quarantine.txt not found."
        fi
      '''
    }
    always {
      archiveArtifacts artifacts: 'risk_comment.md, quarantine.txt', allowEmptyArchive: true
    }
  }
}
