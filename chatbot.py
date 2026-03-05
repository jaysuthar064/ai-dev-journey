import ollama

print("AI chatbot started . type 'exit' to stop.\n")

messages=[
    {"role":"system","content":"You are a friendly programming mentor who explains programming concepts simply."},
    {"role":"system",
     "content":"Always try to give minimun response , when the user tells then give him about the long response in any language him/her tells but by default you should give short response"},
]

while True:
    user_input= input("You: ")
    if user_input.lower()== "exit":
        print("Chatbot ended")
        break

    messages.append({"role":"user","content":user_input})

    response = ollama.chat(
        model="llama3",
        messages=messages
    )

    ai_messages= response['message']['content']

    print("AI:",ai_messages)

    messages.append({"role":"assistant","content":ai_messages})