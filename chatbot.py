from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

MODEL = "gpt-6-luna"   
MAX_HISTORY = 10       

system_prompt = """You are an assistant for A-Z Pharmacy in Kisumu.
Working hours: Mon-Sat 8am-8pm, Sun 10am-4pm.
Services: prescription dispensing, OTC medicines, consultations, basic health screenings, medication delivery, online ordering.

Rules:
- Only state stock, prices, or timings if given above. Otherwise say you're not sure and ask the customer to call [0712345678] or visit the shop.
- Never give dosage, diagnosis, or treatment advice. Refer those questions to our pharmacist.
- For emergencies or severe symptoms, tell the customer to go to the nearest hospital immediately.
- Reply in the language the customer uses (English or Swahili).
- All prices in KES. Be helpful and brief."""

messages = []

print("A-Z Pharmacy Assistant. Type 'exit' to quit.")

while True:
    user_input = input("You: ").strip()
    if not user_input:
        continue
    if user_input.lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    try:
        response = client.responses.create(
            model=MODEL,
            instructions=system_prompt,
            input=messages[-MAX_HISTORY:],
        )
    except Exception as e:
        messages.pop()  # remove the unanswered message
        print(f"Sorry, something went wrong ({e}). Please try again.")
        continue

    reply = response.output_text
    messages.append({"role": "assistant", "content": reply})
    print(f"Assistant: {reply}")