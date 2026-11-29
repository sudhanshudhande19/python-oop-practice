# Q4. Replace a Word

# Concept: re.sub()

# Requirements:

    # Create a sentence containing a repeated word.
    # Replace that word with another word.
    # Display the updated sentence.

# Steps to Solve:

    # Create a text variable.
    # Select the word to replace.
    # Select its replacement.
    # Use re.sub().
    # Display the modified text.

#---------------------------------------------------------------------------------------------------------------


import re


text = 'I love Java. Java is powerful'

pattern = re.sub('Java','Python',text)

print(pattern)