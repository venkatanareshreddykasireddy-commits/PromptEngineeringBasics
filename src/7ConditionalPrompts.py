from openai import OpenAI

def main():
    
    text = """Le printemps est ma saison préférée. Quand les premières fleurs commencent à éclore, 
    et que les arbres se parent de feuilles vertes et tendres, je me sens revivre [...] """
    prompt = f"""You will be provided with a text delimited by triple backticks.
    If the text is written in English, suggest a suitable title for it.
    Otherwise, write 'I only understand English'.```{text}```"""
    response = get_response(prompt)
    print(response)

def get_response(prompt):
    client = OpenAI(api_key="YOUR_API_KEY_HERE")    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}            
        ],
        temperature=0,
        
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    main()