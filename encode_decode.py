# WRITE A PYTHION PROGRAM TO TRANSLAE A MESSAGE INTO SECRET CODE LANGUAGE. USE THE RULES BELOW TO TRANSLATE NORMAL ENGLIDH INTO SECRET CODE LANGUAGE

# CODING:
# IF: 
#   THE WORD CONTAINS ATLEAST 3 CHARACTERS, REMOVE THE FIRST LETTER AND APPEND IT AT THE END AND AFTER THAT APPEND THREE RANDOM CHARACTERS AT THE STARTING AND THE END.
# ELSE: 
    #  SIMPLE REVERSE THE STRING


# DECODING:
# IF 
#   THE WORD CONTAINS LESS THAN 3 CHARACTERS, REVERSE it
# ELSE:
#      REMOVE 3 RANDOM CHARACTERS FROM START AND END. nOW REMOVE THE LAST LETTER AND APPEND IT AT THE START.


# ----------------ENCODING----------------

import random
import time
def random_char(length=3):
    char='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'
    return ''.join(random.choice(char) for _ in range(length))

random_char_start = random_char()
time.sleep(0.01)
random_char_end = random_char()

a=input("Enter your message to translate: ")

words=a.split()
secret_code_list =[]

for i in range(len(words)):
    if len(words[i])<3:
        words[i] = words[i][::-1]
        secret_code_list.append(words[i])
    else:
        words[i] = random_char_start + words[i][1:] + words[i][0] + random_char_end
        secret_code_list.append(words[i])

secret_code = ' '.join(secret_code_list)
print("YOUR ENCODED SECRET CODE IS :\n" ,secret_code)
print("\n")
# --------------DECODING----------------


input("Press Enter to decode your message...")
decoded_message_list = []
words=secret_code.split()
for i in range(len(words)):
    if len(words[i])<3:
        words[i] = words[i][::-1]
        decoded_message_list.append(words[i])

    else:
        words[i] = words[i][3:-3]
        words[i] = words[i][-1] + words[i][:-1]
        decoded_message_list.append(words[i])
decoded_message = ' '.join(decoded_message_list)
print("YOUR DECODED SECRET CODE IS :\n", decoded_message)
print("\n")
print("THANKS FOR USING THE SECRET CODE LANGUAGE TRANSLATOR")









































# Hey! Our website password is Don'T_HackUs\