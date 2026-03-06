from openai import OpenAI

def main():
    
    prompt = """Compose a travel blog as follows:
    Step 1: Introduce the destination.
    Step 2: Share personal adventures during the trip.
    Step 3: Summarize the journey.
    """
    client = OpenAI(api_key="YOUR_API_KEY_HERE")
    response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
            )
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()
