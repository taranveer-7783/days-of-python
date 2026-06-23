def caesar(original_text, shift_amount, cipher_direction):
    if cipher_direction == "decode":
        shift_amount *= -1

    cipher_text = ""

    for letter in original_text:

        if letter.isalpha():

            position = ord(letter) - ord('a')

            new_position = (position + shift_amount) % 26

            new_letter = chr(new_position + ord('a'))

            cipher_text += new_letter

        else:
            cipher_text += letter

    return cipher_text


repeat = "yes"

while repeat == "yes":

    direction = input(
        "Type 'encode' to encrypt, type 'decode' to decrypt:\n"
    ).lower()

    text = input(
        "Type your message:\n"
    ).lower()

    shift = int(
        input("Type the shift number:\n")
    )

    shift %= 26

    if direction == "encode" or direction == "decode":

        result = caesar(
            original_text=text,
            shift_amount=shift,
            cipher_direction=direction
        )

        if direction == "encode":
            print(f"\nHere is the encoded result:\n{result}")
        else:
            print(f"\nHere is the decoded result:\n{result}")

    else:
        print("\nInvalid choice. Please enter 'encode' or 'decode'.")

    repeat = input(
        "\nDo you want to continue? (yes/no)\n"
    ).lower()

print("\nThanks for using the Caesar Cipher. Goodbye! 👋")