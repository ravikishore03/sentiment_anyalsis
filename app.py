from textblob import TextBlob

#Input text
text = "I love programming. It's such a wonderful experience!"

#Create a TextBlob object
blob = TextBlob(text)

#Get the sentiment
polarity = blob.sentiment.polarity
print(f"Sentiment Polarity: {polarity}")

# Sentiment classification
if polarity > 0:
    print("The sentiment is positive.")
elif polarity < 0:
    print("The sentiment is negative.")
else:
    print("The sentiment is neutral.")