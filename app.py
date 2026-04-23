from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import markdown

app = Flask(__name__)

# Configure the Gemini API key from the user's provided key
API_KEY = "AIzaSyAP5MHn356mUWBx-D9uSNBrkk2WidhBaYg"
genai.configure(api_key=API_KEY)

# Use the latest recommended model for text chat
model = genai.GenerativeModel('gemini-2.5-flash')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    if not data or 'message' not in data:
        return jsonify({'error': 'No message provided.'}), 400
    
    user_message = data['message']
    
    try:
        response = model.generate_content(user_message)
        # Convert markdown response to HTML for rendering
        html_response = markdown.markdown(response.text)
        return jsonify({'response': html_response})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
