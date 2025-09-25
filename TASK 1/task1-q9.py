def caesar_encrypt(t, s):
     result = ""
     for i in t:
         if i.isalpha():  # Check if the character is an alphabet letter
             start = ord('A') if i.isupper() else ord('a')
             # Calculate the shifted character's ASCII value
             code = (ord(i) - start + s) % 26 + start
             result += chr(code)
         else:
        # Non-alphabetic characters are added directly to the result
             result += i
     return result
