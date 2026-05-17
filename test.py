from ollama import chat
from config import MODEL_NAME, GREETING

history                 = []
RUNNING                 = True


print(f"== Welcome to Hertabot! The current model is {MODEL_NAME}! Type 'exit' to quit. ==")

user_message= ''
history.append({'role': 'assistant', 'content': GREETING})
print(f"Hertabot: {GREETING}")

while RUNNING:
    user_message = input('Message: ')
    history.append({'role': 'user', 'content': user_message})

    if user_message.strip().lower() == 'exit':
        print('Exiting...')
        RUNNING = False
        break

    response = chat(
        model=MODEL_NAME,
        messages=history,)

    reply = response.message.content
    print(f"Hertabot: {reply}")
    history.append({'role': 'assistant', 'content': reply})