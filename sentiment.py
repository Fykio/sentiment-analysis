import os
from dotenv import load_dotenv
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

load_dotenv()

key = os.getenv("LANGUAGE_KEY")
endpoint = os.getenv("LANGUAGE_ENDPOINT")

client = TextAnalyticsClient(endpoint, AzureKeyCredential(key))

documents_0 = ["These are fake products. Do not buy!"]

documents_1 = ["The food was unacceptable, but the dessert was nice."]

documents_2 = ["I had a wonderful experience at the hotel. The staff were friendly and the rooms were clean. However, the location was a bit noisy at night."]

documents_3 = ["I loved the new restaurant downtown, the food was amazing! However, the service was slow and the ambiance could be better. Overall, I'd still recommend it to friends."]

documents_4 =["This movie was a complete waste of time. The plot was boring, the acting was terrible, and the special effects were laughable. I wouldn't watch it again even if you paid me."]

documents_5 =["The new smartphone is a game-changer! The camera is incredible, the battery life is impressive, and the design is sleek. I'm so glad I upgraded."]

documents_6 = ["Oh, another useless gadget to clutter my life. The 'features' on this thing are just a bunch of gimmicks. I just have to return it."]

documents = ["The weather forecast says it will be sunny tomorrow. I'm planning to go to the park and read a book. Maybe I'll grab a coffee from the café nearby. It's looking like a pretty standard day."]

result = client.analyze_sentiment(documents, show_opinion_mining=True)[0]

print("==== Sentence-level Sentiment Analysis ====")
for sentence in result.sentences:
    print(f"Sentence: {sentence.text} => Sentiment: {sentence.sentiment}")

print("\n==== Overall Document Sentiment Analysis ====")
print(f"Sentiment: {result.sentiment}")
print(f"Confidence Score: {result.confidence_scores}")