from openai import OpenAI

def main():
    text = """The Amazon rainforest covers 5.5 million sq km and produces 20 percent of the world's oxygen..."""
    instructions = "You will be provided with a text delimited by triple backticks. "
    conditions = """If the text is written in English, perform the following:
        1. Generate a suitable title for it.
        2. Summarize it in exactly 2 bullet points.
        3. Identify the main topic in one word.
        Otherwise, write 'I only understand English'. """
    output_format = """Use the following format:
        - Title: <generated title>
        - Summary: <2 bullet points>
        - Topic: <one word>"""
    prompt = instructions + conditions + output_format + f"```{text}```"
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

 #LLM #MachineLearning #ArtificialIntelligence #OpenAI #BeginnerGuide #TechSkills #AITools #DataScience #NaturalLanguageProcessing #DigitalSkills #FutureOfWork #TechForEveryone