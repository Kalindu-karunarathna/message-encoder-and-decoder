alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

#take user inputs
direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
if direction=="encode" or direction=="decode":
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))
else:
    print("sorry...wrong input..pls type 'encode' or 'decode'.\n")

#main function
def func():

#function for encryption
    def encrypt(original_text, shift_amount):
        cipher_text = ""
        for letter in original_text:
            if letter not in alphabet:
                cipher_text+=letter
            else:
                shifted_position = alphabet.index(letter) + shift_amount
                shifted_position %= len(alphabet)
                cipher_text += alphabet[shifted_position]
        print(f"Here is the encoded result: {cipher_text}\n\n")


#function for decryption
    def decrypt(original_text,shift_amount):
        original_t = ""
        for letter in original_text:
            if letter not in alphabet:
                original_t+=letter
            else:
                shift_back = alphabet.index(letter)-shift_amount
                if shift_back<0:
                    index = shift_back+len(alphabet)
                else:
                    index = shift_back
                original_t += alphabet[index]

        print("decode text = "+original_t+"\n\n")

#call relevant function
    if direction=="encode":
        encrypt(original_text=text, shift_amount=shift)
    if direction=="decode":
        decrypt(original_text=text, shift_amount=shift)


func()

tryAgain = input("do you want to try again...type 'y' for yes and 'n' for no.\n")
if tryAgain=='n':
    print("thank you..")

# while loop for repeat try again..
while tryAgain=='y':
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))
    func()
    tryAgain = input("do you want to try again...type 'y' for yes and 'n' for no.\n")
    if tryAgain == 'n':
        print("thank you..")
