from abc import ABC, abstractmethod


class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant doit être strictement positif.")
        self._montant = float(montant)

    @abstractmethod
    def payer(self) -> str:
        """Retourne une chaîne de confirmation du paiement."""
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        if not numero.isdigit() or len(numero) < 12:
            raise ValueError("Numéro de carte invalide.")
        if not cvv.isdigit() or len(cvv) not in (3, 4):
            raise ValueError("CVV invalide.")
        self._numero = numero
        self._cvv = cvv

    def payer(self) -> str:
        masque = self._numero[-4:]
        return f"Paiement de {self._montant:.2f} € effectué par Carte Bancaire (**** {masque})."


class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if "@" not in email:
            raise ValueError("Adresse e-mail PayPal invalide.")
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"Paiement de {self._montant:.2f} € effectué via PayPal ({self._email})."


class Crypto(Paiement):
    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        if not wallet_id or not reseau:
            raise ValueError("Wallet ID et réseau obligatoires.")
        self._wallet_id = wallet_id
        self._reseau = reseau.upper()

    def payer(self) -> str:
        return f"Paiement de {self._montant:.2f} € effectué en Crypto ({self._reseau}, wallet: {self._wallet_id})."


def traiter_paiements(liste: list[Paiement]) -> None:
    """Parcourt la liste et exécute payer() par polymorphisme (sans isinstance)."""
    for p in liste:
        print(p.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(120.50, "4532015112830366", "123"),
        CarteBancaire(49.99, "5412751234123456", "456"),
        PayPal(85.00, "alice@example.com", "tok_abc123"),
        PayPal(15.25, "bob@example.com", "tok_xyz789"),
        Crypto(300.00, "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa", "BTC"),
        Crypto(75.40, "0x71C7656EC7ab88b098defB751B7401B5f6d8976F", "ETH"),
    ]

    traiter_paiements(paiements)