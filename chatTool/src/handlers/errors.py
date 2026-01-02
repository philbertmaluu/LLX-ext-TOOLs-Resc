import openai

def handle_api_error(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except openai.RateLimitError:
        print("\nError: OpenAI API quota exceeded.")
        print("Check billing: https://platform.openai.com/docs/guides/error-codes/api-errors")
    except Exception as e:
        print(f"\nError: {str(e)}")

