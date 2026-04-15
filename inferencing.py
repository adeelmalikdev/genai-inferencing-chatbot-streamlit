from google import genai

client = genai.Client(api_key = "AIzaSyDP3pvwuTqVaElbqxo-1NbFB-owxx6w9WU")

response = client.models.generate_content(
    model = "gemini-3-flash-preview",
    contents = "Explain how AI works in 4 lines?"
)

print(response.text)