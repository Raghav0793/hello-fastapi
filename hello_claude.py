import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY

response = client.beta.messages.create(
    model="claude-opus-5-5",
    max_tokens=1024,
    betas=["server-side-fallback-2026-07-01"],
    fallbacks="default",
    messages=[
        {"role": "user", "content": "In two sentences, what does a forward deployed engineer do?"}
    ],
)

if response.stop_reason == "refusal":
    print("Claude declined this request.")
else:
    for block in response.content:
        if block.type == "text":
            print(block.text)