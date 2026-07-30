class Dasturchi:
    def __init__(self, ism, til, tajriba):
        self.ism = ism
        self.til = til
        self.tajriba = tajriba

    def taqdimot(self):
        print(f"man {self.ism}, {self.til} dasturchisiman, {self.tajriba} yillik tajrbam bor bro.")

    def ish_haqqi(self):
        hisoblangan = self.tajriba * 500
        oylik = min(hisoblangan, 5000)
        print(f"oylik mash xaqingiz: {oylik}$ dollr")


d = Dasturchi("Ali", "Python", 3)
d.taqdimot()
d.ish_haqqi()