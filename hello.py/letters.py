def write_letter(sender, recipient, message):
    return f"From: {sender}\nTo: {recipient}\nMessage: {message}"

def main():
    print(write_letter("Alice", "Bob", "Hello! How are you?"))
    print(write_letter("Charlie", "David", "I hope you're having a great day!"))
    print(write_letter("Eve", "Frank", "Thanks for your help!"))
    print(write_letter("Grace", "Heidi", "Let's catch up soon!"))


def write_letter(receiver, sender, message):
    return f""""
  =========   

    Dear ({receiver}),


    you are cordially invited to the event hosted by ({sender}).


    Sincerely,
    ({sender})
=================================
"""""""""





main()