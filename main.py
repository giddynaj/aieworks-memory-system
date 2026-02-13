# AI Agent Memory System
class SimpleAIAgent:
    def __init__(self, name):
        # String for agent identity
        self.name = name

        # Lists for storing conversation data
        self.conversation_history = []
        self.confidence_scores = []

        #Boolean for agent state
        self.is_active = True

        #Numbers for performance tracking
        self.total_interactions = 0
        self.average_confidence = 0.0

    def process_input(self, user_input):
        #Simulate AI processing
        self.conversation_history.append(user_input)

        #Generate a mock confidence score
        import random
        confidence = round(random.uniform(0.7, 0.99), 2)
        self.confidence_scores.append(confidence)

        #Update counters using operators
        self.total_interactions += 1
        self.average_confidence = sum(self.confidence_scores) / len(self.confidence_scores)

        #Boolean logic for response generation
        if confidence > 0.8:
            response_quality = "high"
        else:
            response_quality = "moderate"

        return f"Processed with {confidence} confidence ({response_quality} quality)"

    def get_status(self):
        return {
            "name": self.name,
            "active": self.is_active,
            "interactions": self.total_interactions,
            "avg_confidence": round(self.average_confidence, 2),
            "recent_conversations": self.conversation_history[-3:] # Last 3 items
        }

# Create and test your AI agent
my_agent = SimpleAIAgent("ChatHelper")
print(my_agent.process_input("Hello, how are you?"))
print(my_agent.process_input("What's the weather like?"))
print(my_agent.get_status())
