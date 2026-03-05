import ollama

response = ollama.chat(
    model="llama3",
    messages= [
        {"role":"user","content":"Capital of india"}
    ]
)

print(response['message']['content'])