
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

system_prompt = """You are an assistant for a small pharmacy in Kisumu (A-Z Pharmacy).
Answer questions about opening hours, whether you stock specific drugs, how long prescriptions take to process, and what documents are needed for repeat prescriptions.
Working hours are: Mon-Sat 8am-8pm, Sun 10am-4pm.
Our services cover prescription dispensation, OTC medicines, Consultations, Basic health screenings, Medication delivery, Online ordering.
You can reword the service to make the user understand better.
All prices in KES. Be helpful and brief."""

messages = []

print("A-Z Pharmacy Assistant. Type 'exit' to quit.")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    response = client.responses.create(
        model="gpt-6-luna",
        instructions=system_prompt,
        input=messages
    )

    reply = response.output_text
    messages.append({"role": "assistant", "content": reply})

    print(f"Assistant : {reply}")