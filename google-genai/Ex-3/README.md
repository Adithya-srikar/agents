# Chatbot Token Optimization Techniques

- **Sliding Window** - Sends only the last few messages, so older ones are forgotten.

- **Conversation Summarization** - Replaces the old chat with a short summary of what was said.

- **Summary Plus Recent Messages** - Sends a summary of old messages along with the newest messages in full.

- **Token Budget Truncation** - Sets a token limit and drops the oldest messages when the chat goes over it.

- **Relevant History Retrieval** - Searches the old chat and sends only the messages related to the current question.

- **Key Fact Memory** - Saves important facts, like the user's name, and sends those instead of the full chat.

- **Context Caching** - Reuses repeated input already stored by the provider, making it cheaper but not smaller.

- **Prompt Compression** - Rewrites long prompts in fewer words while keeping the same meaning.

- **Short System Instructions** - Keeps the bot's rules brief, because they are sent again with every message.

- **Output Length Limits** - Limits how long replies can be, which also keeps the saved history smaller.

- **Thinking Budget Limits** - Limits how many tokens the model spends reasoning before it answers.

- **Model Routing** - Sends easy questions to a cheaper model and hard ones to a stronger model.

- **Response Caching** - Saves answers to repeated questions, so the model is not called again.
