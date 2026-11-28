"""Practical 8: A tiny intent-classification chatbot using scikit-learn.

It uses a small, hand-written set of example messages. Its predictions are
only demonstrations; it should not be used as an official college service.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline


TRAINING_MESSAGES = [
    "hello", "hi there", "good morning", "hey", "is anyone there",
    "good afternoon", "how are you",
    "tell me the class timetable", "when is the next lecture",
    "show my lecture schedule", "what time does class start",
    "where can I see the timetable", "class timings please",
    "how do I pay my college fees", "tell me about fee payment",
    "when is the last date for fees", "where is the fee counter",
    "can I pay fees online", "I need a fee receipt",
    "thank you", "thanks for the help", "goodbye", "bye", "see you later",
    "that is all", "talk to you soon",
]

INTENTS = [
    "greeting", "greeting", "greeting", "greeting", "greeting", "greeting", "greeting",
    "timetable", "timetable", "timetable", "timetable", "timetable", "timetable",
    "fees", "fees", "fees", "fees", "fees", "fees",
    "goodbye", "goodbye", "goodbye", "goodbye", "goodbye", "goodbye", "goodbye",
]

REPLIES = {
    "greeting": "Hello! I can answer simple questions about the timetable and fees.",
    "timetable": "Please check the latest timetable on your college notice board or student portal.",
    "fees": "Please confirm the fee amount and deadline with the college accounts office.",
    "goodbye": "Thanks for chatting. Have a good day!",
}


def explain_prediction(model, message, predicted_intent):
    """Show useful words from the message that the classifier recognised."""
    vectorizer = model.named_steps["tfidfvectorizer"]
    classifier = model.named_steps["multinomialnb"]
    tokens = vectorizer.build_analyzer()(message)
    feature_index = vectorizer.vocabulary_
    class_index = list(classifier.classes_).index(predicted_intent)

    known_tokens = [token for token in tokens if token in feature_index]
    known_tokens.sort(
        key=lambda token: classifier.feature_log_prob_[class_index][feature_index[token]],
        reverse=True,
    )
    return known_tokens[:3]


def main():
    print("PRACTICAL 8 - MINI AI CAMPUS HELP CHATBOT")
    model = make_pipeline(TfidfVectorizer(), MultinomialNB())
    model.fit(TRAINING_MESSAGES, INTENTS)

    print("Ask about greetings, the class timetable or college fees.")
    print("Type 'exit' to close the chatbot.\n")

    while True:
        message = input("You: ").strip()
        if message.lower() == "exit":
            print("Bot: Goodbye!")
            break
        if not message:
            print("Bot: Please type a message first.")
            continue

        probabilities = model.predict_proba([message])[0]
        best_index = int(probabilities.argmax())
        intent = model.classes_[best_index]
        confidence = float(probabilities[best_index])

        if confidence < 0.35:
            print("Bot: I am not confident about that question. Please contact the college office.")
            print("      Confidence: {:.1f}%".format(confidence * 100))
        else:
            print("Bot:", REPLIES[intent])
            print("      Predicted intent:", intent)
            print("      Confidence      : {:.1f}%".format(confidence * 100))
            evidence = explain_prediction(model, message, intent)
            print("      Recognised words:", ", ".join(evidence) if evidence else "none")

    print("\nETHICS AND EXPLAINABILITY")
    print("- The training examples are small and may not represent every student.")
    print("- Confidence is not a guarantee that the answer is correct.")
    print("- Do not enter passwords, personal IDs or private student information.")
    print("- A human college staff member should handle important or sensitive queries.")
    print("- Recognised words give a simple clue, not a complete explanation of the model.")


if __name__ == "__main__":
    main()
