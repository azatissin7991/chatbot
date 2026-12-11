# Terminal Chatbot

A command-line chatbot built directly on the Claude API with the official Anthropic Python SDK. No frameworks: the conversation memory, streaming, retries and cost tracking are all written by hand.

This is stage 1 of a larger project. Later stages add document search (RAG), evals, tools and a web interface. See [Roadmap](#roadmap).

## Features

- **Conversation memory.** The API is stateless, so the program keeps the full message history and sends it with every request.
- **Streaming.** Replies appear word by word as the model writes them.
- **Retries with exponential backoff.** Connection problems and timeouts are retried up to 5 times, waiting 2, 4, 8 and 16 seconds between attempts, with a progress message for each retry.
- **Timeouts.** A request that cannot connect within 5 seconds is treated as failed, so the program never hangs on a dead connection.
- **Refusal and cut-off handling.** The program checks why the model stopped, reports declined requests with the reason given by the API, and warns when a reply hit the token limit.
- **Clean history on failure.** If a turn fails or is declined, the unanswered message is removed so the conversation can continue.
- **Cost tracking.** Each turn prints the input tokens, output tokens and estimated cost.

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/) for managing the project environment
- A [Claude Console](https://platform.claude.com) account with API credits

## Setup

1. Clone the repository and enter the folder:

   ```bash
   git clone https://github.com/azatissin7991/chatbot.git
   cd chatbot
   ```

2. Install the dependencies:

   ```bash
   uv sync
   ```

3. Give the program access to the API, in one of two ways:

   - Sign in with the Anthropic CLI:

     ```bash
     ant auth login
     ```

   - Or set an API key in your terminal:

     ```bash
     export ANTHROPIC_API_KEY="your-key-here"
     ```

## Usage

Start the chatbot:

```bash
uv run chat.py
```

Type a message and press Enter. Type `quit` to exit.

## Configuration

The settings are constants at the top of `chat.py`:

| Setting | Meaning | Default |
|---|---|---|
| `MODEL` | The Claude model that answers | `claude-opus-5-5` |
| `SYSTEM_PROMPT` | Instructions for the bot's role and tone | a short support-assistant prompt |
| `MAX_TOKENS` | Upper limit on the length of one reply | `16000` |
| `MAX_ATTEMPTS` | How many times a failed request is tried | `5` |

## How it works

Each turn follows the same steps:

1. Read the user's message and add it to the history.
2. Send the whole history to the API and stream the reply to the screen.
3. If the connection fails, wait and retry. If every attempt fails, remove the message and report it.
4. Check the stop reason for a refusal or a cut-off reply.
5. Print the token usage and cost, then add the reply to the history.

## Roadmap

- [x] Stage 1: terminal chatbot with memory, streaming, retries and cost tracking
- [ ] Stage 2: answer from a set of documents, with sources (RAG)
- [ ] Stage 3: an eval set and a script that scores answer quality
- [ ] Stage 4: tools the bot can call
- [ ] Stage 5: web interface and deployment
