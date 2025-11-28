import google.generativeai as genai

# Put your API key here directly for testing
genai.configure(api_key="AIzaSyCucyHw-2O4IAnmlxN290HiAQ0SZLl-Vhk")

models = list(genai.list_models())  # convert generator to list

print("MODEL COUNT:", len(models))
for m in models:
    print(m.name)
