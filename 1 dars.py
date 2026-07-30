class Telefon:
    def __init__(self, model, xotira, batareya):
        self.model = model
        self.xotira = xotira
        self.batareya = batareya

    def info(self):
        print(f"{self.model} | {self.xotira} GB | {self.batareya} mAH")

    def zaryad_etarliymi(self, soat):
        kerakli_mah = soat * 200
        if self.batareya >= kerakli_mah:
            print(f"zaratka yetarlcha {soat} soatga {kerakli_mah} mah kerek sizda {self.batareya} boru")
        else:
            print(f"yetarsiz brat {soat} sotga {kerakli_mah} mah kere edi sizda {self.batareya} mAH bor holo")


t = Telefon("iPhone 15", 256, 3200)
t.info()
t.zaryad_etarliymi(10)