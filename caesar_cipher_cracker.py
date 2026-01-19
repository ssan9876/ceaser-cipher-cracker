def brute_force(msg):

    # there is only 26 possible shifts in a ceaser cipher
    # so we are going to try every key
    for key in range(1, 26):
        result = ""

        # we are just rewriting our decryption --
        # code from before

        for char in msg:
            if char.isalpha():
                start = ord('A') if char.isupper() else ord('a')
                result += chr((ord(char) - start - key) % 26 + start)
            else:
                result += char

        print(f"Key {key:2}: {result}")


# need a way to input our text
ciphertext = "Yrzc Trvjri"
brute_force(ciphertext)