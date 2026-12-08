"""
This module connects the model, prompt, memory, and output parser.
It runs one customer message through that workflow and returns
a structured reply the Streamlit page can display.
"""

from src.memory import add_ai_message, add_user_message, get_messages
from src.models import create_chat_model
from src.output_parser import SupportResponse, create_output_parser
from src.prompts import create_chat_prompt


def get_chat_response(session_id: str, user_message: str, model=None) -> SupportResponse:
    """
    Answers one customer message with the LangChain workflow.
    Input: session_id for this chat, and user_message, the text the customer typed.
    Output: a SupportResponse with the reply, intent, confidence, and human-support flag.
    """
    if model is None:
        model = create_chat_model()

    prompt = create_chat_prompt()
    parser = create_output_parser()
    history = get_messages(session_id)

    # Enforce the exact Pydantic schema directly on the Ollama model
    structured_model = model.with_structured_output(SupportResponse)
    chain = prompt | structured_model

    try:
        parsed = chain.invoke(
            {
                "history": history,
                "user_message": user_message,
                "format_instructions": parser.get_format_instructions(),
            }
        )
        # Fallback if the small model returns None
        if parsed is None:
            raise ValueError("Empty structured response")
    except Exception:
        parsed = SupportResponse(
            response=(
                "I'm sorry, I could not prepare a complete answer. "
                "Please try again, or contact human support if you still need help."
            ),
            intent="Other",
            confidence=0.0,
            requires_human_support=True,
        )

    # Save the customer text and the customer-facing reply for the next turn.
    add_user_message(session_id, user_message)
    add_ai_message(session_id, parsed.response)
    return parsed
