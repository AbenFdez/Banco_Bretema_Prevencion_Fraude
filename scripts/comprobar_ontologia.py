#!/usr/bin/env python3
"""Comprueba una ontología exportada de Fabric (botón Export, archivo .rdf).

Compara el archivo con el modelo esperado de Banco Brétema: las nueve entidades,
el número de propiedades de cada una y el origen y el destino de las doce
relaciones.

    python scripts/comprobar_ontologia.py ruta/al/ontology.rdf

El archivo exportado no incluye los enlaces con las tablas, las claves ni las
propiedades que unen cada relación: eso hay que comprobarlo en Fabric.
"""
import sys
from collections import defaultdict

from rdflib import Graph
from rdflib.namespace import OWL, RDF, RDFS

ENTIDADES = {  # entidad: número de propiedades (columnas de su tabla)
    "Oficina": 7, "Gestor": 4, "Cliente": 11, "Cuenta": 6, "Tarjeta": 10,
    "Comercio": 9, "Transaccion": 8, "Alerta": 12, "Revision": 7,
}
RELACIONES = {  # relación: (origen, destino)
    "trabaja_en": ("Gestor", "Oficina"),
    "asignado_a_oficina": ("Cliente", "Oficina"),
    "gestionado_por": ("Cliente", "Gestor"),
    "pertenece_a": ("Cuenta", "Cliente"),
    "vinculada_a": ("Tarjeta", "Cuenta"),
    "del_titular": ("Tarjeta", "Cliente"),
    "pagada_con": ("Transaccion", "Tarjeta"),
    "realizada_en": ("Transaccion", "Comercio"),
    "generada_por": ("Alerta", "Transaccion"),
    "sobre_tarjeta": ("Alerta", "Tarjeta"),
    "afecta_a": ("Alerta", "Cliente"),
    "revisa": ("Revision", "Alerta"),
}


def nombre(uri):
    return str(uri).rsplit("#", 1)[-1]


def main(ruta):
    g = Graph()
    g.parse(ruta, format="xml")
    errores = 0

    props = defaultdict(set)
    for p in g.subjects(RDF.type, OWL.DatatypeProperty):
        dominio = g.value(p, RDFS.domain)
        if dominio is not None:
            props[nombre(dominio)].add(str(g.value(p, RDFS.label)))

    print("ENTIDADES")
    clases = {nombre(c) for c in g.subjects(RDF.type, OWL.Class)}
    for entidad, esperadas in ENTIDADES.items():
        if entidad not in clases:
            print(f"  FALTA  {entidad}")
            errores += 1
            continue
        n = len(props[entidad])
        ok = n == esperadas
        errores += not ok
        print(f"  {'OK    ' if ok else 'REVISA'} {entidad:<12} {n:>2} propiedades" + ("" if ok else f" (se esperaban {esperadas})"))
    for extra in sorted(clases - set(ENTIDADES)):
        print(f"  SOBRA  {extra}")
        errores += 1

    print("\nRELACIONES")
    encontradas = {}
    for r in g.subjects(RDF.type, OWL.ObjectProperty):
        encontradas[nombre(r)] = (nombre(g.value(r, RDFS.domain)), nombre(g.value(r, RDFS.range)))
    for rel, (origen, destino) in RELACIONES.items():
        if rel not in encontradas:
            print(f"  FALTA  {rel}")
            errores += 1
            continue
        o, d = encontradas[rel]
        ok = (o, d) == (origen, destino)
        errores += not ok
        print(f"  {'OK    ' if ok else 'MAL   '} {rel:<20} {o} -> {d}" + ("" if ok else f"   (tiene que ser {origen} -> {destino})"))
    for extra in sorted(set(encontradas) - set(RELACIONES)):
        print(f"  SOBRA  {extra}  {encontradas[extra][0]} -> {encontradas[extra][1]}")
        errores += 1

    print(f"\n{'Todo coincide con el modelo.' if not errores else f'{errores} diferencia(s) con el modelo.'}")
    return 1 if errores else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
