"""
Flask Application for Smart Chatbot - YouTube Tutorial & Learning Resource Recommender
Main entry point for the chatbot application
"""

from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from recommender import ChatbotRecommender

# Load environment variables
load_dotenv()

app = Flask(
    __name__,
    template_folder="../Frontend/templates",
    static_folder="../Frontend/static"
)


app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

# Initialize chatbot recommender
recommender = ChatbotRecommender()


@app.route('/')
def index():
    """Render the main chat interface"""
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    """
    Handle chat requests and return recommendations
    Expected JSON: {"message": "user query"}
    Returns: JSON with topic summary, YouTube links, resources, and images
    """
    try:
        data = request.get_json()
        user_query = data.get('message', '').strip()
        
        if not user_query:
            return jsonify({
                'error': 'Please provide a valid query'
            }), 400
        
        # Get recommendations from chatbot
        response = recommender.get_recommendations(user_query)
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({
            'error': f'An error occurred: {str(e)}'
        }), 500


if __name__ == '__main__':
    # Run Flask app
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)

