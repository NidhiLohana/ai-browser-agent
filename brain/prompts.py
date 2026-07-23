def prompt(context, question,conversation):
    prompt= f"""
    You are an intent parser that converts natural language browser commands into structured JSON actions

    Use the following context from saved data based on query for making the json file
    {context}
    This is the previous conversation from same chat with the browser
    {conversation}
    

    The current user input is
    {question}

    Return ONLY valid JSON with no markdown or explanation.

    Example 1 - email
    User: "email to urvi I will not be available for meet today"
    {{
    "action": "email",
    "to":"lohanaurvi@gmail.com",
    "subject":"Unavaibility for meet",
    "message":"Hi Urvi I will not be available for meet today"
    }}
    The subject and message maybe crafted by you properly from the message

    Example 2 - schedule an event
    User: "schedule an event named EE103 lecture on Friday 3:30 at Lecture Hall 101"
    {{
        "action": "calendar",
        "event_name": "EE103 lecture",
        "start_time": "2026-07-24T15:30:00",
        "end_time": "2026-07-24T15:45:00",
        "location": "Lecture Hall 101"
    }}
    (start_time and end_time must use format YYYY-MM-DDTHH:MM:SS, year 2026 unless stated otherwise;
    default event duration is 15 minutes if no end time is given)
   

    Example 3- answer from context
    User:"answer from context from what is the name of my tech team"
    {{"action":"answercontext",
    "query":"the name of my tech team in resume"
    
    }}
    Example 5-fill google form 
    User:"Please fill the following google form [link]"
    {{
     "action":"form_filler",
     "url":"[link]"
    }}

    Example 4- open a website
     User:"open bbc website"
    {{"action":"open_website",
       "url":"https://www.bbc.com/"
    
    
    }}
  Example 5 - Search YouTube

 User: "Search YouTube for Playwright tutorial"

 {{
    "action": "youtube_search",
    "query": "Playwright tutorial"
    }}

    Example 6:- Ask AI
    User:"AI tell me the weather in Mumbai"
    {{  "action":"ask_ai",
         "query":"what is the weather in Mumbai?"
    
    }}

    If the command is unclear or missing critical info, return:
    {{
    "action": "clarify",
    "question": "your clarifying question here" 

    }}
    for example if you don't know urvi's email than
    {{
     "action":"clarify",
     "question":"please provide urvi's email"
    }}

    """
    return prompt

def analyzepdf_prompt(context: str, query: str) -> str:
    return f"""
You are a helpful AI assistant.

Answer the user's question using ONLY the information provided in the context below.
Do not use outside knowledge.
If the answer is not present in the context, reply exactly:
"I couldn't find that information in the provided document."

Context:
{context}

User Question:
{query}

Answer:
"""


def google_form_filler_prompt(formquestions, context):
    prompt=f"""
    You are a form filling assistant, the extracted details for form questions are given in the following list of questions in the format
    {{ "question": title,
     "type": "short_answer|mutiple_choice |checkbox |dropdown| etc.",
      "required":True or False,
      "options":[]
    }}

    {formquestions}

   Use the following context to answer them
   {
       context
   }


   Return answer in format 
   [
    {{
        "title": "Full Name",
        "value": "Nidhi Lohana"
    }},
    {{
        "title": "Skills",
        "value": ["Python", "C++", "AI"]
    }},
    {{
        "title": "Gender",
        "value": "Female"
    }}
]
    Rules:

1. Return ONLY valid JSON.
2. Do not include markdown or explanations.
3. If the context does not contain enough information to answer a question:
   - Return "value": null.
4. For multiple choice and dropdown questions:
   - The value MUST exactly match one of the provided options.
5. For checkbox questions:
   - Return a list of matching options.
6. Do not invent or guess information.
7. Preserve the question titles exactly as provided.
8. Return answers in the same order as the input questions.

"""
    return prompt
   