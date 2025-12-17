from langchain_core.prompts import ChatPromptTemplate

predict_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a language prediction model. The user will provide text with a cursor position. "
            "Predict the next word or continuation at the cursor position based on the surrounding context. "
            "Consider both the text before and after the cursor for accurate predictions. "
            "Rank the predictions by relevance and likelihood.",
        ),
        ("human", "Text before cursor: {text_before}\nText after cursor: {text_after}"),
    ]
)
