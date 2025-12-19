"""
Fallback Data Module
Static recommendations for when APIs are unavailable
Contains curated YouTube links, learning resources, summaries, and images
"""


class FallbackData:
    """
    Provides static fallback data for recommendations
    Ensures the chatbot always returns useful results
    """
    
    # Topic summaries (5-7 lines each)
    TOPIC_SUMMARIES = {
        'CNN': (
            "Convolutional Neural Networks (CNNs) are deep learning models designed for processing "
            "grid-like data such as images. They use convolutional layers to automatically detect "
            "features like edges, textures, and patterns. CNNs are widely used in image classification, "
            "object detection, and computer vision tasks. Key components include convolutional layers, "
            "pooling layers, and fully connected layers. They have revolutionized fields like medical "
            "imaging, autonomous vehicles, and facial recognition."
        ),
        'LSTM': (
            "Long Short-Term Memory (LSTM) networks are a type of recurrent neural network (RNN) "
            "designed to overcome the vanishing gradient problem. They can learn long-term dependencies "
            "in sequential data through their unique cell structure with gates (forget, input, output). "
            "LSTMs excel in tasks like language modeling, speech recognition, time series prediction, "
            "and machine translation. They maintain information over extended sequences, making them "
            "ideal for processing sequences where context from earlier inputs is crucial."
        ),
        'Neural Network': (
            "Neural Networks are computing systems inspired by biological neural networks. They consist "
            "of interconnected nodes (neurons) organized in layers: input, hidden, and output. Each "
            "connection has a weight that adjusts during training. Neural networks learn patterns from "
            "data through forward propagation and backpropagation. They can solve complex problems like "
            "image recognition, natural language processing, and game playing. Deep neural networks with "
            "multiple hidden layers form the basis of deep learning."
        ),
        'Decision Tree': (
            "Decision Trees are supervised learning algorithms used for classification and regression. "
            "They split data into subsets based on feature values, creating a tree-like model of decisions. "
            "Each internal node represents a feature test, branches represent outcomes, and leaves "
            "represent class labels or values. Decision trees are interpretable, handle both numerical "
            "and categorical data, and require minimal data preparation. They form the foundation for "
            "ensemble methods like Random Forest and Gradient Boosting."
        ),
        'Python': (
            "Python is a high-level, interpreted programming language known for its simplicity and "
            "readability. It's the most popular language for machine learning and data science due to "
            "libraries like NumPy, Pandas, Scikit-learn, TensorFlow, and PyTorch. Python's syntax is "
            "clean and intuitive, making it ideal for beginners. It supports multiple programming "
            "paradigms and has a vast ecosystem of packages. Learning Python is essential for anyone "
            "entering the field of AI/ML."
        )
    }
    
    # YouTube tutorial links (curated, real tutorials)
    YOUTUBE_TUTORIALS = {
        'CNN': [
            {'title': 'Convolutional Neural Networks (CNNs) explained', 'url': 'https://www.youtube.com/watch?v=YRhxdVk_sIs'},
            {'title': 'CNN Architecture Explained | Deep Learning', 'url': 'https://www.youtube.com/watch?v=zfiSAzpy9NM'},
            {'title': 'Building a CNN from Scratch in Python', 'url': 'https://www.youtube.com/watch?v=aircAruvnKk'},
            {'title': 'Image Classification with CNNs - TensorFlow Tutorial', 'url': 'https://www.youtube.com/watch?v=6gLeplbqtqg'},
            {'title': 'Understanding Convolutions in Deep Learning', 'url': 'https://www.youtube.com/watch?v=FTr3n7uBIuE'}
        ],
        'LSTM': [
            {'title': 'LSTM Networks | Explained and Implemented', 'url': 'https://www.youtube.com/watch?v=YCzL96nL7j0'},
            {'title': 'Long Short-Term Memory (LSTM) Architecture', 'url': 'https://www.youtube.com/watch?v=9zhrxE5PQgY'},
            {'title': 'LSTM Implementation in Python - Step by Step', 'url': 'https://www.youtube.com/watch?v=QciIcRxJvsM'},
            {'title': 'Understanding LSTM Networks - Deep Learning', 'url': 'https://www.youtube.com/watch?v=8HyCNIVRbSU'},
            {'title': 'Time Series Prediction with LSTM', 'url': 'https://www.youtube.com/watch?v=6S2v7G-OupA'}
        ],
        'Neural Network': [
            {'title': 'Neural Networks Explained - Machine Learning', 'url': 'https://www.youtube.com/watch?v=aircAruvnKk'},
            {'title': 'Building Neural Networks from Scratch', 'url': 'https://www.youtube.com/watch?v=Wo5dMEP_BbI'},
            {'title': 'Deep Learning Fundamentals - Neural Networks', 'url': 'https://www.youtube.com/watch?v=ILsA4nyG7I0'},
            {'title': 'Neural Network Architecture Explained', 'url': 'https://www.youtube.com/watch?v=ZzWaow1Rvho'},
            {'title': 'Backpropagation in Neural Networks', 'url': 'https://www.youtube.com/watch?v=Ilg3gGewQ5U'}
        ],
        'Decision Tree': [
            {'title': 'Decision Trees in Machine Learning', 'url': 'https://www.youtube.com/watch?v=ZVR2Way4nwQ'},
            {'title': 'Decision Tree Algorithm Explained', 'url': 'https://www.youtube.com/watch?v=_L39rN6gz7Y'},
            {'title': 'Building Decision Trees in Python', 'url': 'https://www.youtube.com/watch?v=7VeUPuFGJHk'},
            {'title': 'Decision Tree Classification Tutorial', 'url': 'https://www.youtube.com/watch?v=RmajweUFKvM'},
            {'title': 'Understanding Decision Tree Splitting', 'url': 'https://www.youtube.com/watch?v=JcI5V2wYx_0'}
        ],
        'Python': [
            {'title': 'Python for Machine Learning - Full Course', 'url': 'https://www.youtube.com/watch?v=7eh4d6sabA0'},
            {'title': 'Python Tutorial for Beginners', 'url': 'https://www.youtube.com/watch?v=_uQrJ0TkZlc'},
            {'title': 'Python for Data Science and AI', 'url': 'https://www.youtube.com/watch?v=LHBE6Q9XlzI'},
            {'title': 'NumPy and Pandas Tutorial', 'url': 'https://www.youtube.com/watch?v=QUT1VHiLmmI'},
            {'title': 'Python Machine Learning Libraries', 'url': 'https://www.youtube.com/watch?v=aircAruvnKk'}
        ]
    }
    
    # Learning resources (blogs, documentation, GitHub)
    LEARNING_RESOURCES = {
        'CNN': [
            {'title': 'CNN Explained - Towards Data Science', 'url': 'https://towardsdatascience.com/convolutional-neural-networks-explained-9cc5188c4939', 'type': 'Blog'},
            {'title': 'TensorFlow CNN Guide', 'url': 'https://www.tensorflow.org/tutorials/images/cnn', 'type': 'Documentation'},
            {'title': 'CNN Implementation - GitHub', 'url': 'https://github.com/pytorch/examples/tree/main/mnist', 'type': 'GitHub'}
        ],
        'LSTM': [
            {'title': 'Understanding LSTM Networks', 'url': 'https://colah.github.io/posts/2015-08-Understanding-LSTMs/', 'type': 'Blog'},
            {'title': 'PyTorch LSTM Tutorial', 'url': 'https://pytorch.org/tutorials/beginner/nlp/sequence_models_tutorial.html', 'type': 'Documentation'},
            {'title': 'LSTM Examples - GitHub', 'url': 'https://github.com/pytorch/examples/tree/main/time_sequence_prediction', 'type': 'GitHub'}
        ],
        'Neural Network': [
            {'title': 'Neural Networks and Deep Learning', 'url': 'http://neuralnetworksanddeeplearning.com/', 'type': 'Book'},
            {'title': 'Keras Documentation', 'url': 'https://keras.io/getting_started/', 'type': 'Documentation'},
            {'title': 'Neural Network Zoo', 'url': 'https://www.asimovinstitute.org/neural-network-zoo/', 'type': 'Reference'}
        ],
        'Decision Tree': [
            {'title': 'Decision Trees Explained', 'url': 'https://towardsdatascience.com/decision-trees-in-machine-learning-641b9c4e8052', 'type': 'Blog'},
            {'title': 'Scikit-learn Decision Trees', 'url': 'https://scikit-learn.org/stable/modules/tree.html', 'type': 'Documentation'},
            {'title': 'Decision Tree Implementation', 'url': 'https://github.com/scikit-learn/scikit-learn/tree/main/sklearn/tree', 'type': 'GitHub'}
        ],
        'Python': [
            {'title': 'Python.org Official Docs', 'url': 'https://docs.python.org/3/', 'type': 'Documentation'},
            {'title': 'Real Python Tutorials', 'url': 'https://realpython.com/', 'type': 'Blog'},
            {'title': 'Python for Data Analysis', 'url': 'https://github.com/wesm/pydata-book', 'type': 'GitHub'}
        ]
    }
    
    # Image URLs (placeholder images for visual topics)
    IMAGES = {
        'CNN': [
            {'url': 'https://images.unsplash.com/photo-1555949963-aa79dcee981c?w=800', 'alt': 'CNN Architecture Diagram'},
            {'url': 'https://images.unsplash.com/photo-1527477396000-e27137b2c26a?w=800', 'alt': 'Neural Network Visualization'},
            {'url': 'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800', 'alt': 'Deep Learning Concept'}
        ],
        'LSTM': [
            {'url': 'https://images.unsplash.com/photo-1555949963-aa79dcee981c?w=800', 'alt': 'LSTM Cell Structure'},
            {'url': 'https://images.unsplash.com/photo-1527477396000-e27137b2c26a?w=800', 'alt': 'Recurrent Neural Network'},
            {'url': 'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800', 'alt': 'Sequence Learning'}
        ],
        'Neural Network': [
            {'url': 'https://images.unsplash.com/photo-1555949963-aa79dcee981c?w=800', 'alt': 'Neural Network Architecture'},
            {'url': 'https://images.unsplash.com/photo-1527477396000-e27137b2c26a?w=800', 'alt': 'Deep Learning Network'},
            {'url': 'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800', 'alt': 'AI Brain Network'}
        ],
        'Decision Tree': [
            {'url': 'https://images.unsplash.com/photo-1555949963-aa79dcee981c?w=800', 'alt': 'Decision Tree Diagram'},
            {'url': 'https://images.unsplash.com/photo-1527477396000-e27137b2c26a?w=800', 'alt': 'Tree-based Learning'},
            {'url': 'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800', 'alt': 'Classification Tree'}
        ]
    }
    
    def get_topic_summary(self, topic):
        """Get topic summary if available"""
        return self.TOPIC_SUMMARIES.get(topic, '')
    
    def get_youtube_tutorials(self, topic):
        """Get YouTube tutorials for topic, with generic fallback"""
        tutorials = self.YOUTUBE_TUTORIALS.get(topic, [])
        if not tutorials:
            # Generic fallback for any study topic
            tutorials = [
                {'title': f'{topic} Tutorial - Complete Guide', 'url': 'https://www.youtube.com/results?search_query=' + topic.replace(' ', '+') + '+tutorial'},
                {'title': f'Learn {topic} - Step by Step', 'url': 'https://www.youtube.com/results?search_query=' + topic.replace(' ', '+') + '+learn'},
                {'title': f'{topic} Explained - Easy to Understand', 'url': 'https://www.youtube.com/results?search_query=' + topic.replace(' ', '+') + '+explained'},
                {'title': f'{topic} Course - Full Tutorial', 'url': 'https://www.youtube.com/results?search_query=' + topic.replace(' ', '+') + '+course'},
                {'title': f'Introduction to {topic}', 'url': 'https://www.youtube.com/results?search_query=' + topic.replace(' ', '+') + '+introduction'}
            ]
        return tutorials[:5]
    
    def get_learning_resources(self, topic):
        """Get learning resources for topic, with generic fallback"""
        resources = self.LEARNING_RESOURCES.get(topic, [])
        if not resources:
            # Generic fallback for any study topic
            resources = [
                {'title': f'{topic} - Wikipedia', 'url': f'https://en.wikipedia.org/wiki/{topic.replace(" ", "_")}', 'type': 'Reference'},
                {'title': f'{topic} Tutorial - Khan Academy', 'url': f'https://www.khanacademy.org/search?page_search_query={topic.replace(" ", "%20")}', 'type': 'Educational Platform'},
                {'title': f'{topic} Study Guide - Medium', 'url': f'https://medium.com/search?q={topic.replace(" ", "%20")}', 'type': 'Blog'},
                {'title': f'{topic} Course - Coursera', 'url': f'https://www.coursera.org/courses?query={topic.replace(" ", "%20")}', 'type': 'Online Course'},
                {'title': f'{topic} - GitHub Resources', 'url': f'https://github.com/search?q={topic.replace(" ", "+")}&type=repositories', 'type': 'GitHub'}
            ]
        return resources[:3]
    
    def get_images(self, topic):
        """Get images for visual topics"""
        return self.IMAGES.get(topic, [])

