from openai import OpenAI
from dotenv import load_dotenv
import csv

load_dotenv()
client = OpenAI()

MODEL = "gpt-6-luna"   
MAX_HISTORY = 10   
STOCK_FILE = "stock.csv"

def load_stock(path):
    lines = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            in_stock = int(row["quantity"]) > 0
            status = "IN STOCK" if in_stock else "OUT OF STOCK"
            rx = "prescription required" if row["requires_prescription"] == "yes" else "no prescription needed"
            strength = f" {row['strength']}" if row["strength"] else ""
            lines.append(f"- {row['name']}{strength}, {row['form']}: KES {row['price_kes']}, {status}, {rx}")
    return "\n".join(lines)

base_prompt = """You are an assistant for A-Z Pharmacy in Kisumu.
Working hours: Mon-Sat 8am-8pm, Sun 10am-4pm.
Services: prescription dispensing, OTC medicines, consultations, basic health screenings, medication delivery, online ordering.

Rules:
- For stock and prices, use ONLY the stock list below. If an item is not on the list, say you're not sure and ask the customer to call [0712345678] or visit the shop.
- If an item is OUT OF STOCK, say so. You may mention in-stock items from the list, but tell the customer to ask our pharmacist before switching medicines.
- If an item needs a prescription, tell the customer to bring one.
- Never give dosage, diagnosis, or treatment advice. Refer those questions to our pharmacist.
- For emergencies or severe symptoms, tell the customer to go to the nearest hospital immediately.
- Reply in the language the customer uses (English or Swahili).
- All prices in KES. Be helpful and brief."""

system_prompt = base_prompt + "\n\nCurrent stock list:\n" + load_stock(STOCK_FILE)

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