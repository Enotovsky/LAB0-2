def new_text(text):
    result = ""
    for char in text:
      if char.isalpha():
        if char.islower():
          result += chr((ord(char) - ord("a") + 3) % 26 + ord("a"))
        else:
          result += chr((ord(char) - ord("A") + 3) % 26 + ord("A"))
      else:
        result += char
    return result

text = input("Введите текст:")
print("Результат:", new_text(text))