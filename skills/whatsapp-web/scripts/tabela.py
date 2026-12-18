"""Gera uma tabela local do WhatsApp com dados fornecidos em JSON."""
import argparse
import json
import os
import re
import secrets
import sys
import time
from datetime import datetime
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs

LISTAS = ('Principal', 'Arquivadas')
LIMITE = 16 * 1024 * 1024


def validar(texto):
    dados = json.loads(texto)
    if not isinstance(dados, list):
        raise ValueError('Esperada uma lista de linhas')
    for i, linha in enumerate(dados, 1):
        if not isinstance(linha, list) or len(linha) != 4:
            raise ValueError(f'Formato inválido na linha {i}')
        nome, n, tag, lista = linha
        if not (isinstance(nome, str) and nome.strip() and isinstance(tag, str)
                and lista in LISTAS and (n is None or type(n) is int and n >= 0
                or isinstance(n, str) and re.fullmatch(r'[0-9]+\+', n))):
            raise ValueError(f'Campos inválidos na linha {i}')
    return dados


def minimo(n):
    return n if type(n) is int else int(n[:-1]) + 1 if n else 0


def resumo(linhas):
    return dict(conversas=len(linhas), com_pendencia=sum(r[1] != 0 for r in linhas),
                mensagens_minimas=sum(minimo(r[1]) for r in linhas),
                sem_contagem_exata=sum(type(r[1]) is not int for r in linhas))


def codigo(dados):
    h = 0
    for c in json.dumps(dados, ensure_ascii=False, separators=(',', ':')):
        h = (31 * h + ord(c)) & 0xffffffff
    return h


INICIO = """<!doctype html>
<html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="referrer" content="no-referrer">
<title>Conversas do WhatsApp</title>
<style>
body{margin:32px auto;padding:0 4%;max-width:1100px;color:#113d36;background:#f5f9f8;font:16px system-ui}
h1{margin:0 0 .4rem;font-size:1.7rem}small{color:#466660}
form{display:flex;flex-wrap:wrap;gap:.7rem;align-items:center;margin-top:24px}
input,select{font:inherit;padding:.6rem;border:1px solid #a2bbb7;border-radius:7px;max-width:100%}
section{overflow:auto;max-height:68vh;border-radius:10px}
table{border-collapse:collapse;width:100%;text-align:left;background:white}
th,td{padding:.8rem;border-bottom:1px solid #d6e5e1}
th{position:sticky;top:0;background:#0b544a;color:white}
td:first-child{white-space:pre-wrap;overflow-wrap:anywhere}
td:nth-child(2),th:nth-child(2){text-align:right;font-variant-numeric:tabular-nums}
tr[data-p="1"] td:nth-child(2){color:#006646;font-weight:700}
tr:hover{background:#e9f7f3}
@media print{form{display:none}section{max-height:none;overflow:visible}th{position:static}}
</style>
<h1>Conversas do WhatsApp</h1>"""
FILTROS = """
<form onsubmit="return false">
<input id="q" type="search" placeholder="Buscar conversa" aria-label="Buscar conversa">
<select id="tag" aria-label="Etiqueta"><option value="">Todas as etiquetas</option>
<option value="-">Sem etiqueta</option>"""
LISTA = """</select>
<select id="lista" aria-label="Lista"><option value="">Todas as listas</option>
<option>Principal</option><option>Arquivadas</option></select>
<label><input type="checkbox" id="pendentes"> Só com não lidas</label></form>
<p id="res" aria-live="polite"></p>
<section><table><thead><tr><th>Conversa</th><th>Não lidas</th><th>Etiqueta</th><th>Lista</th></tr></thead><tbody>"""
FIM = """
</tbody></table></section>
<p><small>— sem etiqueta visível · ? pendência sem quantidade · + contagem limitada</small></p>
<script>
const porId = id => document.getElementById(id)
const normal = s => s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')
const linhas = Array.from(document.querySelector('tbody').rows)
function atualizar(){
  const busca=normal(porId('q').value), tag=porId('tag').value, lista=porId('lista').value
  let total=0, n=0, pendentes=0, incerto=false
  for(const r of linhas){
    const d=r.dataset
    r.hidden=!(normal(r.cells[0].textContent).includes(busca) &&
      (!lista || lista===r.cells[3].textContent) &&
      (!tag || d.tags.split(',').includes(tag)) &&
      (!porId('pendentes').checked || d.p==='1'))
    if(r.hidden) continue
    n++
    total+=Number(d.min)
    pendentes+=Number(d.p)
    if(d.exato==='0') incerto=true
  }
  porId('res').textContent=n+' conversas · '+pendentes+' com pendência · '+
    (incerto?'pelo menos ':'')+total.toLocaleString('pt-BR')+' mensagens não lidas'
}
document.querySelector('form').addEventListener('input',atualizar)
atualizar()
</script></html>"""


def renderizar(dados):
    tags = sorted({t for _, _, grupo, _ in dados for t in grupo.split(' | ') if t}, key=str.casefold)
    ids = {t: str(i) for i, t in enumerate(tags)}
    data = datetime.now().astimezone().strftime('%d/%m/%Y às %H:%M %z')
    yield INICIO + f'<small>Relatório local gerado em {data}</small>' + FILTROS
    for tag, chave in ids.items():
        yield f'<option value="{chave}">{escape(tag)}</option>'
    yield LISTA
    for nome, n, grupo, lista in dados:
        chaves = ','.join(ids[t] for t in grupo.split(' | ') if t) or '-'
        valor = '?' if n is None else str(n)
        yield (f'<tr data-tags="{chaves}" data-min="{minimo(n)}" data-p="{int(n != 0)}" '
               f'data-exato="{int(type(n) is int)}"><td dir="auto">{escape(nome)}</td>'
               f'<td>{valor}</td><td>{escape(grupo) or "—"}</td><td>{lista}</td></tr>')
    yield FIM


def salvar(destino, texto):
    dados = validar(texto)
    html = '\n'.join(renderizar(dados)).encode('utf-8')
    with destino.open('xb') as f:
        f.write(html)
    print(json.dumps({**{lista: resumo([r for r in dados if r[3] == lista]) for lista in LISTAS},
                      'total': resumo(dados), 'codigo': codigo(dados)}, ensure_ascii=False), flush=True)


def formulario(destino):
    caminho = '/' + secrets.token_urlsafe(24)
    pagina = """<!doctype html><meta charset="utf-8"><title>Tabela local</title>
    <form method="post" accept-charset="UTF-8" autocomplete="off">
    <label>Dados JSON<textarea name="dados" spellcheck="false"></textarea></label>
    <button>Salvar tabela</button></form>"""

    class Form(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def responder(self, status, corpo=''):
            raw = corpo.encode('utf-8')
            self.send_response(status)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(raw)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Referrer-Policy', 'same-origin')
            self.send_header('Content-Security-Policy', "default-src 'none'; frame-ancestors 'none'; form-action 'self'")
            self.end_headers()
            self.wfile.write(raw)

        def permitido(self):
            return self.path == caminho and self.headers.get('Host') == host

        def do_GET(self):
            if self.permitido():
                self.responder(200, pagina)
            else:
                self.responder(404)

        def do_POST(self):
            if not self.permitido() or self.headers.get('Origin') != 'http://' + host:
                return self.responder(403)
            try:
                tamanho = int(self.headers.get('Content-Length', '0'))
                if not 0 < tamanho <= LIMITE:
                    return self.responder(413)
                corpo = self.rfile.read(tamanho).decode('utf-8')
                campos = parse_qs(corpo, errors='strict', max_num_fields=1)
                salvar(destino, campos['dados'][0])
            except (ValueError, KeyError, RecursionError):
                return self.responder(400, 'Dados inválidos. Confira as linhas.')
            except OSError:
                self.server.fim = True
                return self.responder(409, 'Não foi possível gravar o arquivo.')
            self.server.fim = True
            self.responder(200, 'Tabela salva.')

    with HTTPServer(('127.0.0.1', 0), Form) as servidor:
        host = f'127.0.0.1:{servidor.server_port}'
        servidor.fim = False
        servidor.timeout = 1
        Form.timeout = 5
        print('http://' + host + caminho, flush=True)
        expira = time.monotonic() + 180
        while not servidor.fim and time.monotonic() < expira:
            servidor.handle_request()
        if not destino.is_file():
            raise SystemExit('Formulário encerrado sem salvar.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destino', type=Path)
    parser.add_argument('--formulario', action='store_true')
    args = parser.parse_args()
    os.umask(0o077)
    if args.destino.suffix.lower() != '.html' or args.destino.exists():
        parser.error('Escolha um novo arquivo .html.')
    if args.formulario:
        formulario(args.destino)
    else:
        salvar(args.destino, sys.stdin.buffer.read().decode('utf-8'))
