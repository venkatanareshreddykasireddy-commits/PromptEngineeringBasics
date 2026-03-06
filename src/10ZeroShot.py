from openai import OpenAI

def main():
    
    prompt = "What is prompt engineering?"
    client = OpenAI(api_key="YOUR_API_KEY_HERE")
    response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
            )
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()
