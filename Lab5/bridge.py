#самсунг и айфон отправука сообщний

#телефоны, у каждого свой способ отправки
class Samsung:
    def send(self, text):
        print(f"(Samsung) отправлено: {text}")


class IPhone:
    def send(self, text):
        print(f"(iPhone) отправлено: {text}")

# абстракция
class Message:
    def __init__(self, phone):
        self.phone = phone

    def deliver(self, content):
        self.phone.send(self.build(content))

    def build(self, content):
        raise NotImplementedError


#разные виды сообщений
class TextMessage(Message):
    def build(self, content):
        return f"СМС: {content}"

class VoiceMessage(Message):
    def build(self, content):
        return f"Голосовое ({len(content)} сек.)"

class StickerMessage(Message):
    def build(self, content):
        return f"Стикер {content}"



samsung = Samsung()
iphone = IPhone()

TextMessage(samsung).deliver("Привет")
TextMessage(iphone).deliver("Привет")
VoiceMessage(samsung).deliver("абвгд")
StickerMessage(iphone).deliver(":)")