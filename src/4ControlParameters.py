from openai import OpenAI

def main():
    
    prompt = "What is prompt engineering?"
    response = get_response(prompt)
    print(response)

def get_response(prompt):
    client = OpenAI(api_key="YOUR_API_KEY_HERE")    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
            {"role": "assistant", "content": "I will format my response in bullet points and in 100 words."}
        ],
        temperature=0,
        max_tokens=100
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    main()
