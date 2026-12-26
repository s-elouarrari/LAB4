from abc import ABC, abstractmethod


def _valider_luhn(numero: str) -> bool:
    """Vérifie la validité d'un numéro de carte via l'algorithme de Luhn."""
    if not numero.isdigit() or len(numero) < 12:
        return False
    chiffres = [int(c) for c in numero[::-1]]
    total = 0
    for i, c in enumerate(chiffres):
        if i % 2 == 1:
            c *= 2
            if c > 9:
                c -= 9
        total += c
    return total % 10 == 0


class Paiement(ABC):
    """Classe abstraite représentant un moyen de paiement générique."""

    def __init__(self, montant: float):
        if not isinstance(montant, (int, float)) or montant <= 0:
            raise ValueError("Le montant doit être un nombre strictement positif.")
        self._montant = float(montant)

    @property
    def montant(self) -> float:
        return self._montant

    @abstractmethod
    def payer(self) -> str:
        """Exécute le paiement et retourne une chaîne de confirmation."""
        pass


class CarteBancaire(Paiement):
    """Paiement par carte bancaire."""

    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        if not _valider_luhn(numero):
            raise ValueError("Numéro de carte bancaire invalide (échec Luhn).")
        if not cvv.isdigit() or len(cvv) not in (3, 4):
            raise ValueError("CVV invalide (3 ou 4 chiffres requis).")
        self._numero = numero
        self._cvv = cvv

    def payer(self) -> str:
        masque = self._numero[-4:]
        return f"Paiement de {self._montant:.2f} € effectué par CarteBancaire (**** {masque})."


class PayPal(Paiement):
    """Paiement via PayPal."""

    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Adresse e-mail PayPal invalide.")
        if not token or len(token) < 4:
            raise ValueError("Token d'API PayPal invalide.")
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"Paiement de {self._montant:.2f} € effectué via PayPal ({self._email})."


class Crypto(Paiement):
    """Paiement en cryptomonnaie."""

    RESEAUX_AUTORISES = {"BTC", "ETH", "SOL", "USDT"}

    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        reseau_upper = reseau.upper()
        if not wallet_id or len(wallet_id) < 6:
            raise ValueError("Identifiant de portefeuille (wallet_id) invalide.")
        if reseau_upper not in self.RESEAUX_AUTORISES:
            raise ValueError(f"Réseau non supporté. Réseaux autorisés : {self.RESEAUX_AUTORISES}")
        self._wallet_id = wallet_id
        self._reseau = reseau_upper

    def payer(self) -> str:
        return f"Paiement de {self._montant:.2f} € effectué en Crypto ({self._reseau}, wallet: {self._wallet_id[:6]}...)."


def traiter_paiements(liste: list[Paiement]) -> list[str]:
    """Parcourt la liste et exécute payer() par polymorphisme (sans isinstance)."""
    confirmations = []
    for paiement in liste:
        message = paiement.payer()
        print(message)
        confirmations.append(message)
    return confirmations


if __name__ == "__main__":
    paiements = [
        CarteBancaire(120.50, "4532015112830366", "123"),
        CarteBancaire(49.99, "49927398716", "456") if False else CarteBancaire(49.99, "4539148803436467", "456"),
        PayPal(85.00, "alice@example.com", "tok_abc123"),
        PayPal(15.25, "bob@example.com", "tok_xyz789"),
        Crypto(300.00, "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa", "BTC"),
        Crypto(75.40, "0x71C7656EC7ab88b098defB751B7401B5f6d8976F", "ETH"),
    ]

    traiter_paiements(paiements)