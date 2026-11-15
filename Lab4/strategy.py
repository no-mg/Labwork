class Sound:
    def make_sound(self):
        pass

class NormalSound(Sound):
    def make_sound(self):
        return "мяу"

class SadSound(Sound):
    def make_sound(self):
        return "мяяу-мрррр-мур"

class Cat:
    def __init__(self, sound):
        self.sound = sound
    
    def make_sound(self):
        print(self.sound.make_sound())

cat = Cat(NormalSound())
cat.make_sound()
cat.sound = SadSound()
cat.make_sound()