"""Confere duas leituras locais da GPT do M8. Python 3.9+, sem dependências."""
import argparse
import os
from pathlib import Path
import stat
import struct
import sys
import zlib

SETOR = 512
LIMITE = 2 * 1024 * 1024


def exigir(condicao, mensagem):
    if not condicao:
        raise ValueError(mensagem)


def ler(nome):
    p = Path(nome)
    exigir(p.suffix.lower() == ".bin" and not nome.startswith(("//", "\\\\"))
           and (not os.path.isreserved(nome) if hasattr(os.path, "isreserved")
                else all(not c.is_reserved() for c in [p, *p.parents]))
           and ":" not in nome[len(p.drive):], "Use arquivos .bin locais.")
    for item in [p, *p.parents]:
        s = item.lstat()
        exigir(not stat.S_ISLNK(s.st_mode) and not getattr(s, "st_file_attributes", 0) & 1024,
               "Escolha uma pasta e arquivos sem links ou redirecionamentos.")
    s = p.stat()
    exigir(stat.S_ISREG(s.st_mode) and SETOR <= s.st_size <= LIMITE,
           "Aceito apenas arquivos comuns de até 2 MiB.")
    with p.open("rb") as arquivo:
        exigir(stat.S_ISREG(os.fstat(arquivo.fileno()).st_mode), "Arquivo inválido.")
        dados = arquivo.read(LIMITE + 1)
    exigir(len(dados) == s.st_size, "A leitura mudou de tamanho.")
    return dados


def tabela(dados, ultimo, reserva):
    exigir(2 * SETOR <= len(dados) <= LIMITE and len(dados) % SETOR == 0,
           "Trecho incompleto ou desalinhado.")
    pos = len(dados) - SETOR if reserva else SETOR
    bloco = bytearray(dados[pos:pos + SETOR])
    assinatura, rev, tam, crc, vazio, atual, espelho, inicio, fim, disco, lba, n, passo, soma = (
        struct.unpack_from("<8sIIIIQQQQ16sQIII", bloco))
    exigir(assinatura == b"EFI PART" and rev == 0x10000 and 92 <= tam <= SETOR
           and vazio == 0, "Cabeçalho GPT ausente ou incompatível.")
    bloco[16:20] = bytes(4)
    exigir(zlib.crc32(bloco[:tam]) == crc, "CRC do cabeçalho inválido.")
    esperado = (ultimo, 1) if reserva else (1, ultimo)
    exigir((atual, espelho) == esperado, "Capacidade ou posição do espelho divergente.")
    exigir(1 < inicio <= fim < ultimo and n > 0 and passo == 128 and n * passo >= 16384,
           "Geometria GPT incompatível com o caso.")
    setores = (n * passo + SETOR - 1) // SETOR
    exigir((fim < lba and lba + setores <= ultimo) if reserva else
           (1 < lba and lba + setores <= inicio), "Tabela fora do espaço reservado.")
    offset = pos + (lba - atual) * SETOR
    exigir(0 <= offset and offset + n * passo <= len(dados), "Faltam entradas na leitura.")
    entradas = dados[offset:offset + n * passo]
    exigir(zlib.crc32(entradas) == soma, "CRC das entradas inválido.")
    return inicio, fim, disco, entradas


def conferir(principal, reserva, capacidade):
    exigir(0 < capacidade < 2**64 and capacidade % SETOR == 0
           and capacidade >= len(principal) + len(reserva), "Capacidade inválida.")
    ultimo = capacidade // SETOR - 1
    dados = tabela(principal, ultimo, False)
    exigir(dados == tabela(reserva, ultimo, True), "GPT principal e reserva divergem.")
    inicio, fim, _, entradas = dados
    mapa = {}
    for pos in range(0, len(entradas), 128):
        linha = entradas[pos:pos + 128]
        if linha[:16] == bytes(16):
            continue
        nome = linha[56:].decode("utf-16le").split("\0", 1)[0].casefold()
        exigir(nome and nome not in mapa, "Nome de partição ausente ou duplicado.")
        mapa[nome] = struct.unpack_from("<QQ", linha, 32)
    exigir({"nvram", "csci", "logo"} <= mapa.keys(), "Partição ou vizinhas ausentes.")
    a, b = mapa["csci"]
    exigir((b - a + 1) * SETOR == 1048576 and mapa["nvram"][1] + 1 == a
           and mapa["logo"][0] == b + 1, "Tamanho ou vizinhas de csci divergentes.")
    anterior = inicio - 1
    alerta = False
    for x, y, nome in sorted((x, y, nome) for nome, (x, y) in mapa.items()):
        exigir(inicio <= x <= fim and inicio <= y <= fim and x > anterior,
               "Sobreposição ou limites fora da área utilizável.")
        if y < x:
            exigir(nome == "flashinfo" and y > mapa["logo"][1] and x == max(v[0] for v in mapa.values()),
                   "Intervalo invertido em uma partição.")
            alerta = True
        anterior = max(x, y)
    print("CRCs e espelho conferidos. Partições em uso:", len(mapa))
    print(f"EMMC_USER, csci entre os setores {a} e {b}, vizinhas nvram e logo.")
    print(f"Início em bytes 0x{a * SETOR:X} | Comprimento em bytes 0x{(b-a+1)*SETOR:X}")
    if alerta:
        print("AVISO: flashinfo tem limites invertidos. Pare para revisão técnica.")
        return 1
    print("Mapa conferido. Isso não confirma a compatibilidade do painel.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("principal")
    parser.add_argument("reserva")
    parser.add_argument("--capacidade", type=int, required=True, help="bytes de EMMC_USER")
    args = parser.parse_args()
    try:
        return conferir(ler(args.principal), ler(args.reserva), args.capacidade)
    except (OSError, UnicodeError, struct.error, OverflowError):
        print("ERRO: leitura local ou formato inválido. Pare para revisão.", file=sys.stderr)
    except ValueError as erro:
        print("ERRO:", erro, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
