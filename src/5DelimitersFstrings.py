from openai import OpenAI

def main():
    
    prompt = """Summarize the text delimited by triple backticks into bullet points.
```What is prompt engineering?```"""
#prompt = """Summarize the text delimited by double quotes into bullet points. ""What is prompt engineering?"" """

#prompt = """Summarize the text delimited by angle brackets into bullet points. <What is prompt engineering?> """

#prompt = """Merge and summarize the text delimited by square brackets and Parentheses into bullet points. [What is prompt engineering?] (A deep dive into prompt engineering)"""
    response = get_response(prompt)
    print(response)

    text = "This is a sample text to summarize"
    prompt1 = f"""Summarize the text delimited by triple backticks into bullet points.
```{text}```"""
    response1 = get_response(prompt1)
    print(response1)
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
