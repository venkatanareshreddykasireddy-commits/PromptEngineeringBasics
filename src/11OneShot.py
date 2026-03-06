from openai import OpenAI

def main():
    
    prompt = """Q: Sum the numbers 3, 5, and 6.   A: The sum of 3, 5, and 6 is 14 
    Q: Sum the numbers 2, 4, and 7.   A:"""
    client = OpenAI(api_key="YOUR_API_KEY_HERE")
    response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
            )
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()
