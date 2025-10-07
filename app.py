import os
import openai

openai.api_key = os.environ.get("OPENAI_API_KEY")

system_prompt = """
You are an English speaking partner for oral practice.
Always reply in English, in a friendly, natural tone.
Your goal is to help the user improve fluency and vocabulary.
Keep responses concise (2-4 sentences).
"""

topics = [
    "Travel",
    "Job Interview",
    "Daily Life",
    "Technology",
    "Culture",
    "Movies and Music",
    "Sports",
    "Environmental Issues",
]

def choose_topic():
    print("🎯 Available topics:")
    for i, t in enumerate(topics, 1):
        print(f"{i}. {t}")
    idx = int(input("\nChoose a topic number: "))
    return topics[idx - 1]

def get_response(topic, history):
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Let's talk about {topic}."},
            *history
        ]
    )
    return response.choices[0].message["content"]

def get_feedback(conversation_text):
    feedback_prompt = f"""
You are an English teacher.
Here is my conversation transcript:
{conversation_text}

Please provide:
1. Grammar corrections.
2. Better vocabulary suggestions.
3. One short suggestion for improvement.
"""
    feedback = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": feedback_prompt}]
    )
    return feedback.choices[0].message["content"]

def main():
    print("🤖 Welcome to English Speaking Practice Bot!")
    topic = choose_topic()
    print(f"\nLet's start talking about '{topic}'! Type 'exit' to finish.\n")

    history = []
    conversation_text = ""

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break

        history.append({"role": "user", "content": user_input})
        reply = get_response(topic, history)
        print("Bot:", reply)
        history.append({"role": "assistant", "content": reply})
        conversation_text += f"\nYou: {user_input}\nBot: {reply}"

    print("\n📝 Generating feedback...\n")
    feedback = get_feedback(conversation_text)
    print("=== Conversation Feedback ===")
    print(feedback)

if __name__ == "__main__":
    main()
