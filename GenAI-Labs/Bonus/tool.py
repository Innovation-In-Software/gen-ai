
# Lab 3a
# Test API with rolling context window

def fetch(url):
    """
    Fetches the content of a given URL and returns it as a string.
    """
    import requests
    response = requests.get(url)
    return response.text

client = OpenAI()

history = []
max_messages = 10  # keeps the most recent user/assistant messages

while True:
    prompt = input("""
    
    Please Enter a Prompt to LLM or 'q' to exit: 

    to use a tool, use the following syntax:
    /fetch <url>
    
    """)

    if prompt.lower() == "q":
        break

    if "/fetch" in prompt:
        url = prompt.split("/fetch")[1].strip().split()[0]
        if not url.startswith("https://") and not url.startswith("http://"):
            url = "https://" + url  # Prepend https:// if not present
        print(f"Fetching content from URL: {url}")
        tool_response = fetch(url)
        history.append({"role": "user", "content": f"[Tool Result - fetch({url})]:\n{tool_response}"})
        print(f"Tool response added to context: {tool_response[:200]}...")  # Print first 200 chars of tool response

    history.append({"role": "user", "content": prompt})

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=history[-max_messages:], # context window of the last 10 messages
        instructions="""
        You are a helpful assistant that has access to tools.
        
        Tool = ['fetch']

        When tool responses are added to your context, you should use them to answer the user query. 
        If the user query is not related to the tool response, you should ignore the tool response and answer the user query directly.

        """,
        temperature=0.75,
        top_p=0.2
    )

    reply = response.output_text

    print(response)

    print(reply)

    history.append({"role": "assistant", "content": reply})
