from transformers import AutoTokenizer, AutoModelForCausalLM
from dataset import schema

# Load model and tokenizer once
model_id = "prem-research/prem-1B-SQL"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")

# Define your schema once (you can expand this)
schema = schema

print("💬 SQL Chat is ready! Type your question or 'exit' to quit.\n")

# Start interactive loop
while True:
    question = input("🧠 Your question: ")
    if question.lower() in ["exit", "quit"]:
        print("👋 Goodbye!")
        break

    prompt = f"{schema}\nQuestion:\n{question}"
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_new_tokens=100)
    sql_query = tokenizer.decode(outputs[0], skip_special_tokens=True)

    print("📝 Generated SQL:\n", sql_query)
    print("-" * 50)
