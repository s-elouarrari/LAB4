import unittest
from paiements import CarteBancaire, PayPal, Crypto, traiter_paiements


class TestPaiements(unittest.TestCase):
    def test_carte_bancaire_valide(self):
        cb = CarteBancaire(100.0, "4532015112830366", "123")
        msg = cb.payer()
        self.assertIn("100.00", msg)
        self.assertIn("CarteBancaire", msg)

    def test_paypal_valide(self):
        pp = PayPal(42.5, "user@example.com", "tok_12345")
        msg = pp.payer()
        self.assertIn("42.50", msg)
        self.assertIn("PayPal", msg)

    def test_crypto_valide(self):
        cr = Crypto(250.0, "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa", "BTC")
        msg = cr.payer()
        self.assertIn("250.00", msg)
        self.assertIn("Crypto", msg)

    def test_montant_negatif_refuse(self):
        with self.assertRaises(ValueError):
            PayPal(-10.0, "user@example.com", "tok_12345")

    def test_numero_carte_invalide(self):
        with self.assertRaises(ValueError):
            CarteBancaire(50.0, "1234567890123456", "123")

    def test_traiter_paiements(self):
        liste = [
            CarteBancaire(10.0, "4532015112830366", "123"),
            PayPal(20.0, "a@b.com", "tok_9999"),
            Crypto(30.0, "0x71C7656EC7ab88b098defB751B7401B5f6d8976F", "ETH"),
        ]
        res = traiter_paiements(liste)
        self.assertEqual(len(res), 3)


if __name__ == "__main__":
    unittest.main()