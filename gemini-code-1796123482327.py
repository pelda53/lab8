from abc import ABC, abstractmethod


# 1. Target (İstemcinin beklediği arayüz)
class OdemeIslemcisi(ABC):
    @abstractmethod
    def ode(self, tutar_tl: float) -> str:
        pass


# 2. Adaptee (Arayüzü farklı olan mevcut sınıf)
class EskiBankaPos:
    def tahsilat_yap(self, kurus: int) -> str:
        return f"EskiBankaPos üzerinden {kurus} kuruş tahsil edildi."


# 3. Adapter (Hedef arayüzü uygular ve çağrıyı Adaptee'ye yönlendirir)
class BankaPosAdaptor(OdemeIslemcisi):
    def __init__(self, eski_pos: EskiBankaPos) -> None:
        self._eski_pos = eski_pos

    def ode(self, tutar_tl: float) -> str:
        kurus = round(tutar_tl * 100)
        return self._eski_pos.tahsilat_yap(kurus)


# 4. Client (İstemci kodu)
def odeme_al(islemci: OdemeIslemcisi, tutar: float) -> None:
    sonuc = islemci.ode(tutar)
    print(sonuc)


if __name__ == "__main__":
    eski_pos = EskiBankaPos()
    adaptor = BankaPosAdaptor(eski_pos)
    odeme_al(adaptor, 149.90)