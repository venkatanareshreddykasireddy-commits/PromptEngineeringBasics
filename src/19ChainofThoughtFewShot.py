from openai import OpenAI

def main():
    
    example = """
    Q: The odd numbers in this group add up to an even number: 9, 10, 13, 4, 2.
    A: Adding all the odd numbers (9, 13) gives 22. The answer is True.
    """
    question = """
    Q: The odd numbers in this group add up to an even number: 15, 13, 82, 7.
    A:
    """
    prompt = example + question
    client = OpenAI(api_key="YOUR_API_KEY_HERE")
    response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
            )
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()