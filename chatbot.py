
import string

# Function to clean user input: lowercase, remove punctuation, trim spaces
def clean_input(text):
    text = text.lower().strip()
    text = text.translate(str.maketrans('', '', string.punctuation))  # removes ?, !, ., etc.
    return text

# Smarter chatbot using keyword-based matching
def simple_chatbot(user_query):
    cleaned_query = clean_input(user_query)

    # Matching using keywords instead of full sentence
    if "total revenue" in cleaned_query or ("revenue" in cleaned_query and "microsoft" in cleaned_query):
        return "Microsoft's total revenue for 2024 is ₹2,45,122 million."

    elif "net income" in cleaned_query:
        return "Net income has decreased by ₹2,838 million (−2.81%) for Apple, and increased by ₹15,775 million (+21.80%) for Microsoft."

    elif "cash flow" in cleaned_query and "apple" in cleaned_query:
        return "Apple’s operating cash flow for 2024 is ₹1,18,254 million."

    elif "asset growth" in cleaned_query and "microsoft" in cleaned_query:
        return "Microsoft's asset growth from 2023 to 2024 is 24.32%."

    elif "revenue growth" in cleaned_query and "tesla" in cleaned_query:
        return "Tesla’s revenue growth in 2024 was just 0.95% over the previous year."

    else:
        return "Sorry, I can only provide information on predefined topics like revenue, net income, asset growth, and cash flow."

# Run the chatbot
user_input = input("Ask a financial question (or type 'exit' to quit): ")

while clean_input(user_input) != "exit":
    print(simple_chatbot(user_input))
    user_input = input("\nAsk another question (or type 'exit' to quit): ")
