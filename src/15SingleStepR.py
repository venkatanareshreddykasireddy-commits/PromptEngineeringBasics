from openai import OpenAI

def main():
    
    calculator = """
    def add(a, b):
        return a + b
    def subtract(a, b):
        return a - b
    def multiply(a, b):
        return a * b
    def divide(a, b):
        return a / b"""
    prompt = f"""Determine if the code delimited by triple backticks is correct or not.Answer by yes or no.```{calculator}```"""
    client = OpenAI(api_key="YOUR_API_KEY_HERE")
    response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
            )
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()