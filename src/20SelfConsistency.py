from openai import OpenAI

def main():
    
    self_consistency_instruction = """Imagine three completely independent experts who reason differently are answering this question. The final answer is obtained by majority vote. The question is: """
    problem_to_solve = """If there are 10 cars in the parking lot and 3 more cars arrive. Half the original number of cars leave. Then, half of the current number of cars arrive. How many cars are there in the parking?"""
    prompt = self_consistency_instruction + problem_to_solve
    client = OpenAI(api_key="YOUR_API_KEY_HERE")
    response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
            )
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()