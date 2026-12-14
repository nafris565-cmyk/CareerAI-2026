from ai_engine import generate_chat_response


def get_chatbot_response(
    user_message,
    conversation_history=None
):
    """Process student messages and return AI responses."""

    if not user_message or not user_message.strip():
        return "Please enter a question."

    try:
        response = generate_chat_response(
            question=user_message.strip(),
            conversation_history=conversation_history or []
        )

        return response

    except Exception as error:
        return f"Chatbot Error: {str(error)}"


def create_chat_message(role, content):
    """Create a conversation message."""

    return {
        "role": role,
        "content": content
    }


def clear_chat_history():
    """Return an empty conversation history."""

    return []