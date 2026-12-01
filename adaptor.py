from abc import ABC, abstractmethod


class OdemeIslemcisi(ABC):
    @abstractmethod
    def ode(self, tutar_tl: float) -> str:
        pass


class EskiBankaPos:
    def tahsilat_yap(self, kurus: int) -> str:
        return f"EskiBankaPos üzerinden {kurus} kuruş tahsil edildi."


class BankaPosAdaptor(OdemeIslemcisi):
    def __init__(self, eski_pos: EskiBankaPos) -> None:
        self._eski_pos = eski_pos

    def ode(self, tutar_tl: float) -> str:
        kurus = round(tutar_tl * 100)
        return self._eski_pos.tahsilat_yap(kurus)


def odeme_al(islemci: OdemeIslemcisi, tutar: float) -> None:
    sonuc = islemci.ode(tutar)
    print(sonuc)


if __name__ == "__main__":
    eski_pos = EskiBankaPos()
    adaptor = BankaPosAdaptor(eski_pos)
    odeme_al(adaptor, 149.90)
