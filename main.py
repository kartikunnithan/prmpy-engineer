import config
from google import genai
client=genai.Client(api_key=config.GEMINI_API_KEY)
def generate_response(prompt,instruction=None,context=None,temperature=0.5):
    full_prompt=""
    if instruction:
        full_prompt+=f"Instruction:{instruction}\n"
    if context:
        full_prompt+=f"Context:{context}\n"
    full_prompt+=f"Prompt:{prompt}"
    response=client.models.generate_content(
        model="gemini-2.0-flash",
        contents=full_prompt,
        generation_config={"temperature":temperature}
    )
    return response.text
def run_temp_experiments(prompt,instruction,context):
    for temp in [0.0,0.3,0.6,1.0]:
        print("="*60)
        print(f"AI response at temperature={temp}")
        print("="*60)
        response=generate_response(prompt,instruction,context,temperature=temp)
        print(response)
        print("\n")
def main():
    print("===AI Randomness and Prompting===\n")
    while True:
        prompt=input("\n Enter the prompt:")
        instruction=input("\nInstruction:")
        context=input("Enter the context:")
        run_temp_experiments(prompt,instruction,context)
        again=input("Want to run another experiment(y/n):").strip().lower()
        if again!="y":
            print("Thanks for exploring")
            break
if __name__=="__main__":
    main()