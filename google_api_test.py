from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="What is the second coldest capital city in the world? Answer only with the city name.",
)

output = interaction.output_text

print(output)
