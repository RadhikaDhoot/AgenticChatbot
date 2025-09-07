from database import run_query
from query_builder import build_query
from llm_client import ask_ollama

conversation_history = []

def save_history(user_input, bot_response, limit=10):
    global conversation_history
    conversation_history.append({"user": user_input, "bot": bot_response})
    if len(conversation_history) > limit:
        conversation_history.pop(0)

def print_history(limit=10):
    global conversation_history
    if not conversation_history:
        print("No history found.")
        return
    print(f"--- Last {min(limit, len(conversation_history))} Conversations ---")
    for turn in conversation_history[-limit:]:
        print(f"You: {turn['user']}")
        print(f"ChatBot: {turn['bot']}")
        print("------")

def conversate():
    print("Chatbot connected to the database")
    print("Hi! I am your virtual assistant. How may I help you?")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Thank you for using the chatbot. Goodbye")
            break

        # handle "history" BEFORE query building
        if user_input.lower().startswith("history"):
            parts = user_input.split()
            limit = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 10
            print_history(limit)
            continue

        # Build query (handle string vs tuple return)
        built = build_query(user_input)
        if isinstance(built, tuple):
            query, params = built
        else:  # default case from query_builder
            query, params = built, {}

        # Run query
        results = run_query(query, params)

        if not results:
            print("No data found for your query.")
            continue

        # Format results
        info_text = "\n".join(str(x) for x in results)

        # Ask Ollama
        prompt = f"User asked: {user_input}\nHere is the Neo4j data:\n{info_text}\nProvide a clear explanation:"
        response = ask_ollama(prompt)

        # Save interaction
        save_history(user_input, response)
