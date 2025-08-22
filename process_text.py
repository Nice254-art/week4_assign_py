# file: process_text.py

# Step 1: Open and read the contents of input.txt
with open("input.txt", "r") as file:
    content = file.read()

# Step 2: Count the number of words
words = content.split()
word_count = len(words)

# Step 3: Convert all text to uppercase
uppercase_content = content.upper()

# Step 4: Write the processed content and word count into output.txt
with open("output.txt", "w") as file:
    file.write("=== PROCESSED TEXT ===\n")
    file.write(uppercase_content + "\n\n")
    file.write(f"Word Count: {word_count}\n")

# Step 5: Print success message
print("✅ Processing complete! Output written to output.txt")
