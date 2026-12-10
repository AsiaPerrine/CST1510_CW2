"""
ai.py - Week 12: ask an AI model questions about the
GitHub repositories dataset.

Groq and OpenAI both use the openai library.
"""

# Import OpenAI to connect to the AI service
# Import OpenAIError to handle API errors
from openai import OpenAI, OpenAIError

# Select Groq as the AI provider
AI_PROVIDER = "groq"

# Store the connection settings for each AI provider
AI_SETTINGS = {
    "groq": {
        # API address used to connect to Groq
        "base_url": "https://api.groq.com/openai/v1",

        # AI model used to generate responses through Groq
        "model": "openai/gpt-oss-120b"
    },
    "openai": {
        # None uses the default OpenAI API address
        "base_url": None,

        # AI model used to generate responses through OpenAI
        "model": "gpt-4o-mini"
    },
}

# Define the instructions that control the AI's behaviour
SYSTEM_PROMPT = (
    "You are a careful data assistant inside a small app. "
    "You are given a summary of the GitHub repositories dataset. "
    "Answer using only that summary. "
    "If the summary does not contain the answer, "
    "say so instead of guessing. Keep answers short."
)


def build_data_summary(df, sample_rows=5):
    """Create a text summary of the dataset for the AI."""

    # Get the total number of rows and column names
    lines = [
        f"The dataset has {len(df)} rows and these columns: "
        f"{', '.join(df.columns)}."
    ]

    # Select numeric columns and exclude the database row ID
    numbers = df.select_dtypes("number").drop(
        columns=["row_id"], errors="ignore"
    )

    # Calculate statistics for numeric columns
    if not numbers.empty:
        lines.append("Numeric columns (count, mean, min, max):")
        lines.append(
            numbers.describe()
            .loc[["count", "mean", "min", "max"]]
            .round(2)
            .to_string()
        )

    # Count categories in non-numeric columns
    for column in df.select_dtypes(exclude="number").columns:
        if 1 < df[column].nunique() <= 20:

            # Get the 10 most common values
            counts = df[column].value_counts().head(10)

            lines.append(
                f"Rows per {column}: "
                + ", ".join(f"{k}: {v}" for k, v in counts.items())
            )

    # Include the first five rows by default
    lines.append(f"First {sample_rows} rows:")
    lines.append(df.head(sample_rows).to_string(index=False))

    # Combine all the information into one string
    return "\n".join(lines)



def make_client(api_key):
    """Create the AI client for the selected provider."""

    # Retrieve the settings for the selected AI provider
    settings = AI_SETTINGS[AI_PROVIDER]

    # Create the AI client using the API key and API address
    return OpenAI(
        api_key=api_key,
        base_url=settings["base_url"]
    )



def ask_ai(question, df, api_key=None, history=None, client=None):
    """Ask a question about the dataset and return the AI's answer.

    history: stores the previous conversation.
    client: allows testing without making a real API request.
    """

    # Check whether an AI client already exists
    if client is None:

        # Check whether an API key has been provided
        if not api_key:
            return "No API key found. See the Ask AI page for how to add one."

        # Create the AI client
        client = make_client(api_key)

    # Prepare the AI instructions and dataset summary
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "system", "content": build_data_summary(df)},
    ]

    # Add the previous conversation if available
    messages += history or []

    # Add the user's current question
    messages.append({"role": "user", "content": question})

    # Send the request to the selected AI model
    try:
        response = client.chat.completions.create(
            model=AI_SETTINGS[AI_PROVIDER]["model"],
            messages=messages,
            temperature=0.2,
        )

    # Handle errors returned by the AI service
    except OpenAIError as error:
        return f"The AI service returned an error: {error}"

    # Return the AI's answer as text
    return response.choices[0].message.content