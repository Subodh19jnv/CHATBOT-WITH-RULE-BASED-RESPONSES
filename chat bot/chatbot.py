# Import necessary libraries
import re  # For regular expression operations
import random  # For choosing random responses

class RuleBasedChatbot:
    """A rule-based chatbot using regex to match user input to
    """

    def __init__(self):
        """Initializes the chatbot with predefined rules and responses."""
        self.rules ={
            # Rule for capturing the user's name
            r"my name is (.*)": [
                "Nice to meet you, {0}!",
                "Hello {0}, how can I help you today?"
            ],
            # Rule for asking the chatbot's name
            r"what is your name\?": [
                "I'm RuleBot 4.0!",
                "You can call me RuleBot."
            ],
            # Rule for asking the Rulebot
            r"what is RuleBot\?": [
                "RuleBot is a simple rule-based chatbot. It uses regular expressions to match user inputs to predefined responses.",
                "For example, if you ask \"what is RuleBot?\", it replies:",
                "I'm RuleBot 4.0!",
                "You can call me RuleBot.",
                "It does not use AI or machine learning; it responds based on patterns and rules coded by the developer."
            ],
            # Rule for asking how the chatbot is doing
            r"how are you\?": [
                "I'm doing well, thank you for asking!",
                "I'm a computer program, so I'm always at 100%! How are you?"
            ],

            # Rule for asking about the chatbot's capabilities
            r"what can you do\?": [
                "I can chat with you, answer questions about myself, and provide weather updates for specific cities.",
                "I can help you with basic queries and have a friendly conversation!"
            ], 
            # Rule for asking about the chatbot's version
            r"what version are you\?": [
                "I am RuleBot 4.0, a simple rule-based chatbot.",
                "I'm currently running version 4.0 of RuleBot."
            ],
            # Rule for asking about the chatbot's purpose
            r"what is your purpose\?": [    
                "My purpose is to assist you with basic queries and provide a friendly chat experience.",
                "I am here to answer your questions and have a conversation with you!"
            ],
            # Rule for asking about the Codsoft
            r"what is Codsoft\?": [
                "Codsoft is a fictional software company that develops simple rule-based chatbots like me.",
                "Codsoft creates chatbots to help users with basic queries and provide a friendly chat experience.",
                "CodSoft is an IT company that provides software development, training, and internship opportunities. It is known for offering online internships and learning programs in fields like web development, data science, and machine learning."
            ],
            # Rule for asking about the weather in a specific city
            r"what's\s+the\s+weather\s+in\s+(.*)\?": [
                "I'm not connected to a live weather service, but I bet the weather in {0} is lovely!",
                "I can't check the real weather, but let's just say it's sunny in {0}."
         ],
            # General greetings
            r"(hi|hello|hey)": [
                "Hello!",
                "Hi there!",
                "Hey!"
            ],
            # Rule for asking for help
            r"help": [
                "How can I assist you?",
                "You can ask me about the weather, my name, or just say hi!"
            ],
            # Exit conditions
            r"(bye|quit|exit)": [
                "Goodbye!",
                "See you later!",
                "Exiting chat. Have a great day!"
            ]
      }
        
        # A list of fallback responses for when no rule is matched
        self.fallbacks = [
            "I'm not sure I understand. Can you rephrase?",
            "Sorry, I didn't get that.",
            "Can you ask something else?"
        ]
        
        # A simple mechanism to log unhandled queries for future improvement
        self.unhandled_log = []

    def get_response(self, user_input):
        """
        Finds a matching rule for the user input and returns a response.
        """
        # Iterate through the rules dictionary
        for pattern, responses in self.rules.items(): # Use re.search to find a match, ignoring case
            match = re.search(pattern, user_input, re.IGNORECASE)
            
            if match: # A rule was matched. Choose a random response from the list.
                response = random.choice(responses)
                
               # If the pattern has groups, format the response with
                if match.groups():
                    return response.format(*match.groups())
                else:
                    return response
        
        # If the loop completes without finding a match, log the query and return a fallback.
        self.log_unhandled_query(user_input)
        return random.choice(self.fallbacks)

    def log_unhandled_query(self, user_input):
        """Logs unhandled user inputs for future improvement."""
        self.unhandled_log.append(user_input)
        print(f"(DEBUG: Logged unhandled query: '{user_input}')")

    def start_chat(self):
        """
        The main loop that runs the chatbot conversation.
        """
        print("RuleBot 2.0: Hello! I am a rule-based chatbot. You can type 'bye' to exit.")
        while True:
            user_input = input("You: ")
            response = self.get_response(user_input)
            print(f"RuleBot 4.0: {response}")
            
            # Check for exit keywords after responding, so "bye" is shown before exiting.
            if re.search(r"bye|quit|exit", user_input, re.IGNORECASE):
                break

# This block ensures the code runs only when the script is executed directly
if __name__ == "__main__":
    bot = RuleBasedChatbot()
    bot.start_chat()