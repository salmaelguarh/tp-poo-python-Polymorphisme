from animaux import Chien, Chat, Vache, Robot, faire_parler

animaux = [Chien(), Chat(), Chien()]
for a in animaux:
    faire_parler(a)

print("--- Extensions ---")

for a in [Chien(), Chat(), Vache(), Robot()]:
    faire_parler(a)