class Vebsayt:
    def __init__(self, domen, til, oylik_tashrif):
        self.domen = domen
        self.til = til
        self.oylik_tashrif = oylik_tashrif

    def info(self):
        print(f"domen: {self.domen} | Texnalogya: {self.til} | Oylik odam kirishi: {self.oylik_tashrif}")

    def mashhurlik(self):
        if self.oylik_tashrif < 10000:
            daraja = "Bashlangich"
        elif 10000 <= self.oylik_tashrif <= 100000:
            daraja = "Urta"
        else:
            daraja = "Mashxur"
        
        print(f"{self.domen} — {daraja} sayit")


v = Vebsayt("uzum.uz", "React", 250000)
v.info()
v.mashhurlik()