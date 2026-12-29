# -*- coding: UTF-8 -*-
"""
Modulo di utilità per la normalizzazione dei caratteri tedeschi (umlaut)
nei nomi delle stazioni meteorologiche.
"""


def RMUmlauts(PathFile: str) -> None:
    """
    Legge il file indicato in codifica latin-1, sostituisce le vocali con dieresi
    nei rispettivi dittonghi ASCII e sovrascrive il file.

    Args:
        PathFile: Percorso completo del file da bonificare.
    """
    with open(PathFile, "r", encoding="latin-1") as fin:
        Cont = fin.read()

    # Sostituzione minuscole (ö -> oe, ä -> ae, ü -> ue)
    Cont = Cont.replace("\xf6", "oe")
    Cont = Cont.replace("\xe4", "ae")
    Cont = Cont.replace("\xfc", "ue")

    # Sostituzione maiuscole (Ö -> Oe, Ä -> Ae, Ü -> Ue)
    Cont = Cont.replace("\xd6", "Oe")
    Cont = Cont.replace("\xc4", "Ae")
    Cont = Cont.replace("\xdc", "Ue")

    with open(PathFile, "w", encoding="utf-8") as fout:
        fout.write(Cont)
