from openai import OpenAI

def main():
    
    client = OpenAI(api_key="YOUR_API_KEY_HERE")
    response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages = [{"role": "user", "content": "Today the weather is fantastic"},
                        {"role": "assistant", "content": "positive"},
                        {"role": "user", "content": "I don't like your attitude"},
                        {"role": "assistant", "content": "negative"},
                        {"role": "user", "content": "That shot selection was awful"}                        
            ],
            temperature = 0
            )
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()
