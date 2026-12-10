from google import genai

client = genai.Client(api_key="AQ.Ab8RN6J5eFFxv58ghkSTkz6sqIkdI82jOw4KENjdhhzd9o1jsg")

for model in client.models.list():
    print(model.name)
