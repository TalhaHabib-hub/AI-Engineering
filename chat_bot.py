# This code defines a main() function and runs it only when I execute the file directly, not when another script imports it,
# If you run this file directly, Python sets its __name__ to '__main__' , so main() runs. If another file imports it, __name__ becomes the filename instead.

def bot(message):
   answer = 'bot: Hello, how can I help you'
   return answer


def  main():
  user_input = input('Ask Something')
  bot_answer = bot(user_input)
  print(bot_answer)

if __name__ == '__main__' :
   main() 