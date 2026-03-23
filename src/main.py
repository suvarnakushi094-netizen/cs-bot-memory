from memory import get_user_memory, add_memory
from prompts import build_prompt
from llm import get_response


def chat():

    print("Customer Support Bot started")
    print("Type 'exit' anytime to stop\n")

    # words indicating conversation finished
    end_words = [
        "thanks",
        "thank you",
        "thnks",
        "ok thanks",
        "no other questions",
        "no other qs",
        "thats all",
        "that's all",
        "done",
        "bye",
        "ok bye"
    ]

    while True:

        user_id = input("Enter user id: ")

        if user_id.lower() == "exit":
            break

        print(f"\nHello User {user_id} 👋")
        print("How can I help you?\n")

        while True:

            question = input("User: ")

            # manual exit
            if question.lower() == "exit":
                print("Session ended\n")
                break

            # retrieve memory
            past_memory = get_user_memory(user_id)

            # build prompt
            prompt = build_prompt(past_memory, question)

            # get answer
            answer = get_response(prompt)

            print("Bot:", answer, "\n")

            # store memory
            add_memory(user_id, question, answer)

            # check if conversation should end automatically
            if any(word in question.lower() for word in end_words):

                print("Session completed for this issue ✅\n")

                break


chat()