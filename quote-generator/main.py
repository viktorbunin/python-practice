import random

quotes = [
    ("America is another name for opportunity.", "Ralph Waldo Emerson"),
    ("Give me your tired, your poor, your huddled masses yearning to breathe free.", "Emma Lazarus"),
    ("The American, by nature, is optimistic. He is experimental, an inventor and a builder who builds best when called upon to build greatly.", "John F. Kennedy"),
    ("America is a tune. It must be sung together.", "Gerald Stanley Lee"),
    ("In America, anyone can become president. That’s one of the risks you take.", "Adlai Stevenson"),
    ("America was not built on fear. America was built on courage, on imagination and an unbeatable determination to do the job at hand.", "Harry S. Truman"),
    ("The United States is the greatest country in the world. And I say that without any hesitation.", "Barack Obama"),
    ("America is great because she is good. If America ceases to be good, America will cease to be great.", "Alexis de Tocqueville"),
    ("We hold these truths to be self-evident, that all men are created equal, that they are endowed by their Creator with certain unalienable Rights, that among these are Life, Liberty and the pursuit of Happiness.", "Declaration of Independence (Thomas Jefferson)"),
    ("America is the land of the free and the home of the brave.", "Francis Scott Key"),
]

def get_random_quote():
    return random.choice(quotes)

random_quote = get_random_quote()
print(f"Quote of the Day:\n\"{random_quote[0]}\" - {random_quote[1]}")

if __name__ == "__main__":
   get_random_quote()
