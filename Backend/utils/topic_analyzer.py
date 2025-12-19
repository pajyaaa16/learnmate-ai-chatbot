"""
Topic Analyzer Module
Analyzes user queries to identify AI/ML topics and determine if they need visual aids
"""

import re


class TopicAnalyzer:
    """
    Analyzes user queries to extract topics and determine
    if the topic would benefit from visual diagrams/images
    """
    
    # Common AI/ML topics and their keywords
    TOPIC_KEYWORDS = {
        'CNN': ['cnn', 'convolutional neural network', 'convolution', 'image classification'],
        'LSTM': ['lstm', 'long short term memory', 'recurrent', 'sequence'],
        'Neural Network': ['neural network', 'neural net', 'deep learning', 'perceptron'],
        'Decision Tree': ['decision tree', 'tree', 'classification tree'],
        'Random Forest': ['random forest', 'ensemble', 'bagging'],
        'SVM': ['svm', 'support vector machine', 'support vector'],
        'K-Means': ['k-means', 'k means', 'clustering', 'unsupervised'],
        'Linear Regression': ['linear regression', 'regression', 'linear model'],
        'Logistic Regression': ['logistic regression', 'classification', 'sigmoid'],
        'Gradient Descent': ['gradient descent', 'optimization', 'gradient'],
        'Backpropagation': ['backpropagation', 'backprop', 'neural network training'],
        'Python': ['python', 'programming', 'code'],
        'TensorFlow': ['tensorflow', 'tf', 'tensor'],
        'PyTorch': ['pytorch', 'torch'],
        'Scikit-learn': ['scikit-learn', 'sklearn', 'scikit learn'],
        'Pandas': ['pandas', 'dataframe', 'data manipulation'],
        'NumPy': ['numpy', 'array', 'numerical computing']
    }
    
    # Topics that benefit from visual diagrams
    VISUAL_TOPICS = [
        'CNN', 'LSTM', 'Neural Network', 'Decision Tree', 'Random Forest',
        'Gradient Descent', 'Backpropagation', 'K-Means', 'SVM'
    ]
    
    def analyze_topic(self, user_query):
        """
        Analyze user query to identify the main topic
        
        Args:
            user_query (str): User's input query
            
        Returns:
            dict: {'topic': str, 'is_visual': bool}
        """
        query_lower = user_query.lower()
        
        # Find matching topic
        topic = self._identify_topic(query_lower)
        
        # Check if topic benefits from visual aids
        is_visual = topic in self.VISUAL_TOPICS
        
        return {
            'topic': topic,
            'is_visual': is_visual
        }
    
    def _identify_topic(self, query_lower):
        """
        Identify the main topic from query
        
        Args:
            query_lower (str): Lowercase user query
            
        Returns:
            str: Identified topic name
        """
        # Check each topic's keywords
        for topic, keywords in self.TOPIC_KEYWORDS.items():
            for keyword in keywords:
                if keyword in query_lower:
                    return topic
        
        # Extract potential topic from query (capitalize first letter of each word)
        # For queries like "explain cnn" or "what is lstm"
        words = query_lower.split()
        for word in words:
            # Check if word matches a topic (case-insensitive)
            word_upper = word.upper()
            if word_upper in self.TOPIC_KEYWORDS:
                return word_upper
            
            # Check partial matches
            for topic in self.TOPIC_KEYWORDS.keys():
                if word_upper in topic.upper() or topic.upper() in word_upper:
                    return topic
        
        # For general study topics, extract the main subject
        # Remove common question words and extract meaningful terms
        stop_words = {'what', 'is', 'the', 'a', 'an', 'explain', 'learn', 'tutorial', 'guide', 'about', 'how', 'to', 'give', 'me', 'related', 'video', 'videos', 'please', 'can', 'you', 'tell', 'show', 'want', 'need', 'help', 'with', 'understanding', 'study', 'course', 'introduction', 'basics', 'beginner', 'advanced', 'intermediate'}
        
        meaningful_words = [word for word in words if word not in stop_words and len(word) > 2]
        
        if meaningful_words:
            # Capitalize each word
            topic = ' '.join(word.capitalize() for word in meaningful_words[:3])  # Take up to 3 words
            return topic
        
        # If no meaningful words found, return a generic topic
        return 'General Study Topic'

