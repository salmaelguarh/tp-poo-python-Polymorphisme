from abc import ABC, abstractmethod


def luhn_valide(numero: str) -> bool:
    """Vérifie un numéro de carte avec l'algorithme de Luhn."""
    if not numero.isdigit() or len(numero) < 13:
        return False
    total = 0
    for i, chiffre in enumerate(reversed(numero)):
        n = int(chiffre)
        if i % 2 == 1:      # un chiffre sur deux, en partant de la droite
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant doit être strictement positif.")
        self._montant = float(montant)

    @abstractmethod
    def payer(self) -> str:
        """Retourne une chaîne de confirmation."""


class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        if not luhn_valide(numero):
            raise ValueError("Numéro de carte invalide.")
        if not (cvv.isdigit() and len(cvv) in (3, 4)):
            raise ValueError("CVV invalide.")
        self._numero = numero
        self._cvv = cvv

    def payer(self) -> str:
        masque = "**** **** **** " + self._numero[-4:]
        return f"Paiement par carte bancaire de {self._montant:.2f} € confirmé (carte {masque})"


class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if "@" not in email:
            raise ValueError("Adresse e-mail invalide.")
        if not token:
            raise ValueError("Token d'API manquant.")
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"Paiement PayPal de {self._montant:.2f} € confirmé (compte {self._email})"


class Crypto(Paiement):
    RESEAUX = ("BTC", "ETH", "SOL")

    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        if not wallet_id:
            raise ValueError("Identifiant de portefeuille manquant.")
        if reseau not in self.RESEAUX:
            raise ValueError(f"Réseau inconnu : {reseau}")
        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self) -> str:
        return f"Paiement Crypto de {self._montant:.2f} € confirmé ({self._reseau}, portefeuille {self._wallet_id})"


def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(49.99, "4539578763621486", "123"),
        CarteBancaire(120, "4111111111111111", "4567"),
        PayPal(25.5, "ali@example.com", "tok_abc123"),
        PayPal(300, "sara@example.com", "tok_xyz789"),
        Crypto(75, "0xA1B2C3", "BTC"),
        Crypto(1500, "0xD4E5F6", "ETH"),
    ]
    traiter_paiements(paiements)