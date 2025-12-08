from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def hello_world():
    """
    返回 Hello World 的 JSON 格式回應
    """
    response_data = {
        "message": "Hello World",
        "status": "success",
        "code": 200
    }
    return jsonify(response_data)

@app.route('/api/info')
def api_info():
    """
    額外的 API 端點，提供更多資訊
    """
    info_data = {
        "application": "Flask Hello World API",
        "version": "1.0.0",
        "author": "Your Name",
        "endpoints": [
            {
                "path": "/",
                "method": "GET",
                "description": "Returns Hello World message"
            },
            {
                "path": "/api/info",
                "method": "GET",
                "description": "Returns API information"
            }
        ]
    }
    return jsonify(info_data)

if __name__ == '__main__':
    # 在 Codespace 中需要設定 host='0.0.0.0' 才能對外訪問
    app.run(debug=True, host='0.0.0.0', port=5000)