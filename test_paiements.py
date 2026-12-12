import unittest
from paiements import CarteBancaire, PayPal, Crypto, Paiement


class TestPaiements(unittest.TestCase):
    def test_carte(self):
        msg = CarteBancaire(49.99, "4539578763621486", "123").payer()
        self.assertIn("49.99", msg)
        self.assertIn("carte", msg)

    def test_paypal(self):
        msg = PayPal(25.5, "ali@example.com", "tok").payer()
        self.assertIn("25.50", msg)
        self.assertIn("PayPal", msg)

    def test_crypto(self):
        msg = Crypto(75, "0xA1B2C3", "BTC").payer()
        self.assertIn("75.00", msg)
        self.assertIn("Crypto", msg)

    def test_montant_negatif(self):
        with self.assertRaises(ValueError):
            PayPal(-5, "ali@example.com", "tok")

    def test_luhn_invalide(self):
        with self.assertRaises(ValueError):
            CarteBancaire(10, "1234567890123456", "123")

    def test_classe_abstraite(self):
        with self.assertRaises(TypeError):
            Paiement(10)


if __name__ == "__main__":
    unittest.main()