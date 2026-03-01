from openai import OpenAI

def main():
    
    prompt = "Generate a table containing 5 movies I should watch if I am an action lover, with columns for Title and Rating."
    #prompt = "Generate a list containing the names of the top 5 cities to visit."
    #prompt = "Generate an unordered list containing the names of the top 5 cities to visit."
    #prompt = """Merge and summarize the text delimited by square brackets and Parentheses into bullet points. [What is prompt engineering?] (A deep dive into prompt engineering)"""
    #prompt = "Provide a structured paragraph with clear headings and subheadings about the benefits of regular exercise on overall health and well-being."
    response = get_response(prompt)
    print(response)

    text = "Once upon a time in a quaint little village, there lived a curious young boy named David. David was [...]"
    instructions = "You will be provided with a text delimited by triple backticks. Generate a suitable title for it. "
    output_format = """Use the following format for the output:
- Text: <text we want to title>
- Title: <the generated title>"""
    prompt1 = instructions + output_format + f"```{text}```"    
    response1 = get_response(prompt1)
    print(response1)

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