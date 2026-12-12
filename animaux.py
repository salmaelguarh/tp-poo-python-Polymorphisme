class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")


class Chien(Animal):
    def parler(self):
        return "Ouaf !"


class Chat(Animal):
    def parler(self):
        return "Miaou !"


def faire_parler(animal):
    print(animal.parler())
class Vache(Animal):
    def parler(self):
        return "Meuh !"


class Robot:  # n'hérite PAS d'Animal
    def parler(self):
        return "Bip bop !"