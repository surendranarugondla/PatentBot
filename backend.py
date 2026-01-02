from flask import Flask, request, jsonify
from flask_cors import CORS
from orchestrator_agent import orchestrator

app = Flask(__name__)
CORS(app)

@app.route('/api/search', methods=['POST'])
def search_patents():
    try:
        data = request.get_json()
        query = data.get('query', '')
        
        if not query:
            return jsonify({'error': 'Query is required'}), 400
        
        result = orchestrator.process_request(query)
        return jsonify({'result': result})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)