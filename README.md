## A-Z Pharmacy Assistant

A simple command-line chatbot for A-Z Pharmacy in Kisumu. It answers questions about opening hours, services, prescriptions, and whether a medicine is in stock.

### Setup

1. Install the dependencies:

   ```
   pip install openai python-dotenv
   ```

2. Create a `.env` file with your API key:

   ```
   OPENAI_API_KEY=your-key-here
   ```

### Usage

```
python chatbot.py
```

Type a question and press Enter. Type `exit` to quit.

### Stock list

Products are listed in `stock.csv` (name, category, strength, form, price in KES, quantity, prescription required). The prices and quantities are sample data, so replace them with real values. Restart the script after editing the file.

### Notes

- The bot does not give dosage or diagnosis advice and refers those questions to the pharmacist.
- It answers stock and price questions only from `stock.csv`.

## By

Brian Mawazo