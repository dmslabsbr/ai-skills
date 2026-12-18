"""Cria o relatório HTML e imprime a mesma comparação em Markdown."""
import argparse
import json
from decimal import Decimal
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import quote, urlsplit


COLUNAS = ("Loja e vendedor", "Produto e variante", "Preço e pagamento",
           "Frete", "Impostos extras", "Total", "Prazo")


def moeda(valor):
    if valor is None:
        return "A confirmar"
    return "R$ " + f"{valor:,.2f}".translate(str.maketrans(".,", ",."))


def url_segura(url):
    partes = urlsplit(url)
    if partes.scheme not in ("http", "https") or not partes.hostname or partes.username:
        raise ValueError(f"Link de oferta ou foto inválido: {url}")
    return quote(url, safe=":/?&=#%+,;@!~-._")


def markdown(texto):
    texto = " ".join(texto.split())
    for char in "\\|[]*_<>":
        texto = texto.replace(char, "\\" + char)
    return texto


def preparar(oferta):
    for campo in ("preco", "frete", "impostos"):
        valor = oferta.get(campo)
        if valor is None and campo != "preco":
            continue
        valor = Decimal(str(valor))
        if not valor.is_finite() or valor < 0 or valor != valor.quantize(Decimal("0.01")):
            raise ValueError(f"Valor inválido em {campo}")
        oferta[campo] = valor
    oferta["total"] = None
    if oferta.get("frete") is not None and oferta.get("impostos") is not None:
        oferta["total"] = oferta["preco"] + oferta["frete"] + oferta["impostos"]
    return oferta


def linha(oferta, destaque):
    link = url_segura(oferta["url"])
    vendedor = oferta.get("vendedor")
    loja = oferta["loja"]
    if vendedor and vendedor != loja:
        loja += " · " + vendedor
    campos = [loja, oferta["produto"], moeda(oferta["preco"]),
              "Grátis" if oferta.get("frete") == 0 else moeda(oferta.get("frete")),
              "Inclusos" if oferta.get("impostos") == 0 else moeda(oferta.get("impostos")),
              "Incompleto" if oferta["total"] is None else moeda(oferta["total"]),
              oferta.get("prazo") or "A confirmar"]
    md = [markdown(texto) for texto in campos]
    html = [escape(texto) for texto in campos]
    md[1] = f"[{md[1]}]({link})"
    foto = ""
    if oferta.get("foto"):
        imagem = url_segura(oferta["foto"])
        foto = f'<img src="{escape(imagem)}" alt="" loading="lazy" referrerpolicy="no-referrer">'
        md[1] += f" [Foto]({imagem})"
    html[1] = f'<a href="{escape(link)}" target="_blank" rel="noopener noreferrer">{foto}{html[1]}</a>'
    for indice, detalhe in ((1, oferta.get("detalhes")), (2, oferta["pagamento"])):
        if detalhe:
            md[indice] += " · " + markdown(detalhe)
            html[indice] += f"<small>{escape(detalhe)}</small>"
    if destaque:
        indice = 5 if oferta["total"] is not None else 2
        md[indice] = "**" + md[indice] + "**"
    classe = ' class="melhor"' if destaque else ""
    celulas = "".join(f'<td data-label="{label}"><div>{valor}</div></td>'
                      for label, valor in zip(COLUNAS, html))
    return "| " + " | ".join(md) + " |", f"<tr{classe}>{celulas}</tr>"


def gerar(dados, destino):
    ofertas = [preparar(item) for item in dados["ofertas"]]
    ofertas.sort(key=lambda o: (o["total"] is None, o["total"] if o["total"] is not None else o["preco"]))
    campo = "total" if ofertas and ofertas[0]["total"] is not None else "preco"
    titulo = "Menor total com entrega" if campo == "total" else "Menor preço sem entrega"
    melhor = ofertas[0][campo] if ofertas else None
    vencedores = [o for o in ofertas if o[campo] == melhor]
    resumo = " • ".join(dict.fromkeys(o["produto"] + " · " + o["loja"] for o in vencedores))
    if not ofertas:
        titulo, resumo = "Disponibilidade", "Nenhuma oferta confirmada"
    valor = moeda(melhor) if ofertas else "Sem ofertas"
    md = [f"**{markdown(dados['titulo'])}** · {markdown(dados['data'])}",
          markdown(dados["criterios"]), f"**{titulo} — {valor}** · {markdown(resumo)}",
          "", "| " + " | ".join(COLUNAS) + " |", "|" + "---|" * len(COLUNAS)]
    linhas = []
    for oferta in ofertas:
        texto, html = linha(oferta, oferta[campo] == melhor)
        md.append(texto)
        linhas.append(html)
    if not linhas:
        md.append("| — | Nenhuma oferta confirmada | — | — | — | — | — |")
        linhas.append('<tr><td colspan="7">Nenhuma oferta confirmada</td></tr>')
    notas = list(dados.get("notas", []))
    if any(o["total"] is None for o in ofertas):
        notas.append("Os totais incompletos dependem da confirmação do frete ou de impostos adicionais.")
    md.append("")
    md.extend("- " + markdown(n) for n in notas)
    template = Template((Path(__file__).parent.parent / "assets" / "relatorio.html").read_text(encoding="utf-8"))
    pagina = template.substitute(
        titulo=escape(dados["titulo"]), data=escape(dados["data"]), criterios=escape(dados["criterios"]),
        rotulo=titulo, valor=valor, resumo=escape(resumo),
        quantidade=f"{len(ofertas)} ofertas" if len(ofertas) != 1 else "1 oferta",
        cabecalho="".join(f'<th scope="col">{c}</th>' for c in COLUNAS),
        linhas="\n".join(linhas), notas="".join(f"<li>{escape(n)}</li>" for n in notas))
    destino.write_text(pagina, encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dados", type=Path)
    parser.add_argument("destino", type=Path)
    args = parser.parse_args()
    gerar(json.loads(args.dados.read_text(encoding="utf-8"), parse_float=Decimal), args.destino)
