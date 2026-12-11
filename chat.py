import anthropic
import time

client = anthropic.Anthropic(
    timeout = anthropic.Timeout(60.0, connect = 5.0),
    max_retries = 0,
)

MODEL = "claude-opus-5-5"
SYSTEM_PROMPT = "You are a support assistant. Speak in a professional tone. Answer in two or three senteces."
MAX_TOKENS = 16000
MAX_ATTEMPTS = 5

messages = []

def print_usage(response):
    cost = response.usage.input_tokens*4/1_000_000+response.usage.output_tokens*20/1_000_000
    print(f"Input tokens: {response.usage.input_tokens}")
    print(f"Output tokens: {response.usage.output_tokens}")
    print(f"Estimated cost: ${cost:.4f}")
    
while True:
    user_message = input("You: ")
    if user_message == "quit":
        break
    if user_message == "":
        continue

    messages.append({"role":"user","content":user_message})
    response = None
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            with client.messages.stream(
                model = MODEL,
                max_tokens = MAX_TOKENS,
                messages = messages,
                system = SYSTEM_PROMPT,
            ) as stream:
                for text in stream.text_stream:
                    print(text, end="", flush=True)
                print()
                response = stream.get_final_message()
                break
        except anthropic.APIConnectionError:
            if attempt < MAX_ATTEMPTS:
                print(f"Connection problem. Retrying ({attempt}/{MAX_ATTEMPTS})")
                time.sleep(2**attempt)
        except anthropic.APIStatusError as error:
            print(error.status_code, error.message)
            break

    if response is None:
        print("Could not get a reply.")
        messages.pop()
        continue
    if response.stop_reason == "max_tokens":
        print("Reply was cut off")
    if response.stop_reason == "refusal":
        if response.stop_details:
            print(response.stop_details.explanation)
        print("Model declined to answer")
        messages.pop()
        continue

    print_usage(response)
        
    messages.append({"role":"assistant", "content":response.content})
