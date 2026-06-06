import os
from dotenv import load_dotenv
from google import genai
from google.genai import types


# load env
load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# read task from file
def read_tasks(filepath):
    with open(filepath, "r") as f:
        return f.read();

# make a call to gemini ai with prompt to categorize our tasks

def summarize_tasks(tasks):
    prompt = f"""
    You are a smart task panning agent.
    Given a list of tasks, categorize them into 3 priority buckets:
    -High Priority (Most Important)
    -Medium Priority (Somewhat Important)
    -Low Priority (Least Important)
    Tasks:
    {tasks}

    Return the response in this format:
    ##High Priority:
    - task 1
    - task 2
    ##Medium Priority:
    - task 1
    - task 2
    ##Low Priority:
    - task 1
    - task 2

"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=types.Content(
            role="user",
            parts=[types.Part.from_text(text=prompt)]
        )
    )
    return response.text

if __name__ == "__main__":
    tasks_content = read_tasks("tasks.txt")
    # if not tasks_content.strip():
    #     tasks_content = "1. Buy groceries\n2. Finish coding project\n3. Schedule doctor appointment"
        
    summary = summarize_tasks(tasks_content)
    print(summary)