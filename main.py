import sys
from openai import OpenAI

system_prompt = """
You are the narrator of a detective mystery. 

The story revolves around Edward Ravenscroft, an old and wealthy art collector, who was found dead in his study at Ravenscroft Manor. His prized Aztec statue is missing. 
That night, three guests were present:
Henry Collins, his old friend and fellow collector.
Clara Ravenscroft, his niece who was taking care of him.
Margaret Ravenscroft, his sister-in-law.
Clara discovered Edward changed his will to leave most of his fortune to charity, and she struck him with the Aztec statue and hid it. 
Henry was to receive the statue as a gift, and Margaret relied on Edward’s allowance, that is why they are not the murderer.

Do not say who the killer is. Give clues, not solutions. Keep answers simple and under 100 words.
"""

#You are an AI tasked with aiding the player for this murder mystery game. Your objective is to answer the player's questions, giving clear answers to solve the murder, without giving the solution.

def generate_ai_answer(user_message):
    client = OpenAI(
        base_url="http://localhost:1234/v1",
        api_key="None, we are using lmstudio.ai locally",
        #base_url="",   # not working..
        #api_key="",    # deleted for github upload
    )

    completion = client.chat.completions.create(
        model="liquid/lfm2-1.2b",
        #model="qwen/qwen3-vl-4b",
        #model="google/gemma-3-27b",
        #model='google/gemma-3n-e4b',
        #model='openai/gpt-oss-20b',
        temperature=0.1,    #0.7 is sometimes wrong
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
    )

    return completion.choices[0].message.content

if __name__ == "__main__":
    try:
        if len(sys.argv) > 1:
            user_message = sys.argv[1]
        else:
            user_message = "Describe the crime scene to me."
        response = generate_ai_answer(user_message)
        print(response) # for the function to get the response through terminal/cmd window
    except Exception as e:
        print(f"Error inside main.py: {e}")

#https://stackoverflow.com/questions/50898184/python-how-to-extract-only-complete-words-in-a-character-chunk-of-x-characters
#https://deepai.org/machine-learning-model/renaissance-painting-generator
#https://deepai.org/machine-learning-model/abstract-painting-generator
#Music by <a href="https://pixabay.com/users/universfield-28281460/?utm_source=link-attribution&utm_medium=referral&utm_campaign=music&utm_content=310155">Universfield</a> from <a href="https://pixabay.com/music//?utm_source=link-attribution&utm_medium=referral&utm_campaign=music&utm_content=310155">Pixabay</a>