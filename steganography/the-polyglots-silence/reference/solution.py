
import base64

def rot13(text):
    return "".join([chr((ord(c) - ord('a') + 13) % 26 + ord('a')) if 'a' <= c <= 'z' else 
                    chr((ord(c) - ord('A') + 13) % 26 + ord('A')) if 'A' <= c <= 'Z' else c for c in text])

# Step 1: Fix header (PDF to JPG) and extract strings
# Step 2: Find the zero-width characters in the decoy sentence
text_with_zwc = "To be or not to be, that is the question.​‌​‌​‌​​​​‌‌​​‌​​​‌‌​‌​‌​‌‌​‌‌​​​‌​​‌​​‌​‌​​​‌‌‌​​‌‌​​​‌​‌‌‌​‌‌​​‌‌​​​‌‌​‌‌​‌‌​‌​‌​‌​‌​‌​‌‌​​‌‌‌​‌‌​​​‌​​‌​​​‌‌‌​‌​​​‌‌​​​‌‌​‌​‌​‌​‌‌​‌​​‌​‌‌​​​​‌​​‌​​‌​‌‌​‌​​​​‌​​‌​​‌​‌​​​‌‌​​‌​​‌​‌​​‌​‌​​​​​‌​‌​‌‌​​‌​​​‌​​​‌​​​‌​‌​‌‌‌‌​‌​​‌​​‌‌‌‌​‌‌​‌​​‌​‌​​​​‌​​‌​‌​​​​​‌‌​​‌​‌​‌​‌​‌‌‌​‌‌​‌​​​​‌​​​‌‌​​‌‌​​​‌​​‌‌​‌‌​‌​‌​​​‌‌​​​‌‌​​​​​‌‌​​​‌‌​‌‌​‌‌‌​​‌‌‌​‌​​​‌​​‌‌‌​​‌​​‌‌​‌​​‌‌​​‌​​‌​‌​‌​‌​‌‌‌​‌‌‌​‌​‌‌​​​​​‌‌​​​​​‌‌​‌‌‌‌​‌‌‌‌​​​​‌‌​​​‌‌​‌​‌​‌‌‌​‌‌​​‌​​​​‌‌​​​‌​‌​‌‌​​​​‌‌‌‌​‌​​‌​​​‌‌​​‌‌​‌‌​‌​‌​‌‌​​​​​‌‌​​​​​‌‌​​‌​​​‌‌​‌‌​​​‌‌​​‌​​​‌‌​‌‌‌​​‌​​​​‌​​​‌‌​‌​​​‌‌​​​‌​​‌​​​‌‌​​​‌‌‌​​‌​‌​​​‌‌‌​‌​‌‌​‌​​‌‌‌‌​‌​​‌​​‌‌‌​​​‌‌​​​​​‌​​‌‌​‌​‌​​‌​​​​​‌‌​​​​​​‌‌‌‌​‌" # Extracted from file
extracted_bin = ""
for char in text_with_zwc:
    if char == '\u200b': extracted_bin += '0'
    elif char == '\u200c': extracted_bin += '1'

# Step 3: Binary to Base64
chunks = [extracted_bin[i:i+8] for i in range(0, len(extracted_bin), 8)]
b64_str = "".join([chr(int(c, 2)) for c in chunks])
print(f"Base64 found: {b64_str}")

# Step 4: Decode and ROT13
decoded = base64.b64decode(b64_str).decode()
print(f"Decoded: {decoded}")
# Final flag extraction...
