import openai

def get_ai_insights(df):
    prompt = f"Analyze this hotel data and give pricing recommendations, warnings, and opportunities:\n{df.tail(30).to_dict()}"

    try:
        client = openai.OpenAI()  # new 1.x client
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content

    except openai.RateLimitError:
        return "🤖 AI insights temporarily unavailable: quota limit reached."
    except openai.OpenAIError as e:
        return f"🤖 AI insights could not be generated: {str(e)}"
    except Exception as e:
        return f"🤖 Unexpected error: {str(e)}"