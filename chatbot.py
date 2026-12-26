
def get_response(name, message, age, gender):

    message = message.lower().strip()

    if not message:
        return "Please enter your health-related question."

    if "fever" in message:
        return (
            f"Hello {name}, fever can occur due to different "
            "causes, including infections. Stay hydrated and "
            "monitor your temperature. Seek medical advice "
            "if it persists or becomes severe."
        )

    elif "headache" in message:
        return (
            f"{name}, headaches can have several causes, "
            "including stress, dehydration, or lack of sleep. "
            "Rest and drink enough water. Seek medical help "
            "for sudden or severe headaches."
        )

    elif "cold" in message:
        return (
            f"{name}, common cold symptoms may include "
            "sneezing, a runny nose, and congestion. "
            "Rest and stay hydrated."
        )

    elif "cough" in message:
        return (
            f"{name}, cough can occur due to infections, "
            "allergies, or irritation. If you experience "
            "breathing difficulty or persistent symptoms, "
            "consult a healthcare professional."
        )

    elif "stomach pain" in message or "stomach ache" in message:
        return (
            f"{name}, stomach pain can have different causes. "
            "If the pain is severe, persistent, or accompanied "
            "by vomiting or fever, seek medical attention."
        )

    elif "bye" in message:
        return f"Goodbye {name}! Take care."

    elif "hello" in message or "hi" in message:
        return f"Hello {name}! How can I help you today?"

    else:
        return (
            f"{name}, I can provide general health information. "
            "Please describe your symptoms clearly. "
            "For medical concerns, consult a qualified doctor."
        )
