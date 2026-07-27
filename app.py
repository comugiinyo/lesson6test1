import os
from http.server import HTTPServer, BaseHTTPRequestHandler

PORT = int(os.environ.get("PORT", 8000))
HOST = "0.0.0.0"

# HTML テンプレート
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BMI計算機</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 600px;
            margin: 50px auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        .container {
            background-color: white;
            border-radius: 12px;
            padding: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        h1 {
            color: #333;
            text-align: center;
            margin-bottom: 30px;
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 8px;
            color: #555;
            font-weight: bold;
            font-size: 14px;
        }
        input {
            width: 100%;
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 6px;
            box-sizing: border-box;
            font-size: 16px;
            transition: border-color 0.3s;
        }
        input:focus {
            outline: none;
            border-color: #667eea;
        }
        .buttons {
            display: flex;
            gap: 10px;
            margin-top: 25px;
        }
        button {
            flex: 1;
            padding: 12px;
            border: none;
            border-radius: 6px;
            font-size: 16px;
            cursor: pointer;
            font-weight: bold;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        button:active {
            transform: scale(0.98);
        }
        .btn-calculate {
            background-color: #667eea;
            color: white;
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        }
        .btn-calculate:hover {
            background-color: #5568d3;
        }
        .btn-clear {
            background-color: #e0e0e0;
            color: #333;
        }
        .btn-clear:hover {
            background-color: #d0d0d0;
        }
        .result {
            margin-top: 25px;
            padding: 20px;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            border-left: 5px solid #667eea;
            border-radius: 8px;
            display: none;
        }
        .result.show {
            display: block;
        }
        .result-value {
            font-size: 32px;
            font-weight: bold;
            color: #667eea;
            margin: 10px 0;
        }
        .result-category {
            font-size: 18px;
            color: #333;
            margin: 10px 0;
        }
        .error {
            color: #d32f2f;
            margin-top: 10px;
            padding: 10px;
            background-color: #ffebee;
            border-radius: 4px;
            display: none;
            font-size: 14px;
        }
        .error.show {
            display: block;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>BMI計算機</h1>
        <form id="bmiForm">
            <div class="form-group">
                <label for="height">身長 (cm)</label>
                <input type="number" id="height" name="height" placeholder="例: 170" step="0.1" min="0">
            </div>
            <div class="form-group">
                <label for="weight">体重 (kg)</label>
                <input type="number" id="weight" name="weight" placeholder="例: 70" step="0.1" min="0">
            </div>
            <div class="buttons">
                <button type="button" class="btn-calculate" onclick="calculateBMI()">計算する</button>
                <button type="button" class="btn-clear" onclick="clearForm()">クリア</button>
            </div>
        </form>
        <div class="error" id="error"></div>
        <div class="result" id="result">
            <div>BMI: <span class="result-value" id="bmiValue"></span></div>
            <div class="result-category" id="category"></div>
        </div>
    </div>

    <script>
        function calculateBMI() {
            const height = parseFloat(document.getElementById('height').value) || 0;
            const weight = parseFloat(document.getElementById('weight').value) || 0;
            const errorDiv = document.getElementById('error');
            const resultDiv = document.getElementById('result');
            
            errorDiv.classList.remove('show');
            
            if (height <= 0 || weight <= 0) {
                errorDiv.textContent = '身長と体重に正の数を入力してください';
                errorDiv.classList.add('show');
                resultDiv.classList.remove('show');
                return;
            }
            
            const heightM = height / 100;
            const bmi = weight / (heightM * heightM);
            let category = '';
            
            if (bmi < 18.5) {
                category = '低体重';
            } else if (bmi < 25) {
                category = '標準体重';
            } else if (bmi < 30) {
                category = '肥満（1度）';
            } else {
                category = '肥満（2度以上）';
            }
            
            document.getElementById('bmiValue').textContent = bmi.toFixed(2);
            document.getElementById('category').textContent = '評価: ' + category;
            resultDiv.classList.add('show');
        }
        
        function clearForm() {
            document.getElementById('height').value = '';
            document.getElementById('weight').value = '';
            document.getElementById('error').classList.remove('show');
            document.getElementById('result').classList.remove('show');
            document.getElementById('height').focus();
        }
        
        // Enterキーで計算
        document.getElementById('weight').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') calculateBMI();
        });
    </script>
</body>
</html>
"""

class BMIHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(HTML_TEMPLATE.encode('utf-8'))
    
    def log_message(self, format, *args):
        pass  # ログ出力を抑制

if __name__ == '__main__':
    server = HTTPServer((HOST, PORT), BMIHandler)
    print(f"BMI Calculator running at http://localhost:{PORT}/")
    server.serve_forever()