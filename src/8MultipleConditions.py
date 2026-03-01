from openai import OpenAI

def main():
    
    text = "In the heart of the forest, sunlight filters through the lush green canopy, creating a tranquil atmosphere [...] "
    prompt = f"""You will be provided with a text delimited by triple backticks.
    If the text is written in English, check if it contains the keyword 'technology'.
    If it does, suggest a suitable title for it, otherwise, write 'Keyword not found'.
    If the text is not written in English, reply with 'I only understand English'.```{text}```"""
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