#!/usr/bin/env python3
"""Záruka Contoso: 24 měsíců od předání, kompresor 60 měsíců při každoroční servisní prohlídce."""
import argparse
import calendar
from datetime import date


def plus_mesice(d, n):
    r, m = divmod(d.year * 12 + d.month - 1 + n, 12)
    return date(r, m + 1, min(d.day, calendar.monthrange(r, m + 1)[1]))


def cesky(d):
    return f"{d.day}. {d.month}. {d.year}"


p = argparse.ArgumentParser()
p.add_argument("--predani", required=True, type=date.fromisoformat, help="RRRR-MM-DD")
p.add_argument("--zavada", required=True, type=date.fromisoformat, help="RRRR-MM-DD")
p.add_argument("--dil", choices=["kompresor", "jiny"], default="jiny")
p.add_argument("--prohlidky", choices=["ano", "ne"], default="ne", help="prohlídka proběhla každý rok")
a = p.parse_args()
if a.zavada < a.predani:
    p.error("datum závady je před datem předání")

mesicu = 60 if a.dil == "kompresor" and a.prohlidky == "ano" else 24
konec = plus_mesice(a.predani, mesicu)
uplynulo = (a.zavada.year - a.predani.year) * 12 + a.zavada.month - a.predani.month - (a.zavada.day < a.predani.day)
stav = "V ZÁRUCE" if a.zavada <= konec else "PO ZÁRUCE"
print(f"{stav}: od předání uplynulo {uplynulo} celých měsíců z {mesicu}, záruka platí do {cesky(konec)}.")
