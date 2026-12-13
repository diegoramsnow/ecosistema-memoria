"""Uso: python -m cruce_contratos SECOP.xlsx NEYLA.xlsx PROTOTIPO.xlsm SALIDA.xlsx [--vigencia 2026] [--hoja "CONTRATOS 2026"]"""
import argparse
import sys
from datetime import date

from .nucleo import ejecutar


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="cruce_contratos")
    p.add_argument("secop"); p.add_argument("neyla"); p.add_argument("prototipo"); p.add_argument("salida")
    p.add_argument("--vigencia", type=int, default=date.today().year)
    p.add_argument("--hoja")
    a = p.parse_args(argv)
    res = ejecutar(a.secop, a.neyla, a.prototipo, a.salida, a.vigencia, a.hoja)
    for k, v in res.resumen.items():
        print(f"{k}: {v}")
    for x in res.avisos:
        print("AVISO:", x)
    return 0


if __name__ == "__main__":
    sys.exit(main())
