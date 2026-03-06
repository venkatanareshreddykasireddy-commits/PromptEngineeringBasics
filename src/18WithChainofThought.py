from openai import OpenAI

def main():
    
    prompt = """Q: You start with 15 apples in your collection. At the applestore, you 
    purchase 8 new apples. Then, you lend 3 to your friend and 2 to your cousin. Later, 
    you visit another applestore and buy 5 more apples. How many apples do you have now? 
    A: Let's think step by step"""
    client = OpenAI(api_key="YOUR_API_KEY_HERE")
    response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
            )
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()