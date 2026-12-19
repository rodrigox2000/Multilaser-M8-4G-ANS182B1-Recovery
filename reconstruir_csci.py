"""Reproduz a imagem de referência a partir do TXT publicado. Python 3.9+."""
from hashlib import sha256
from pathlib import Path
import sys

SHA_TXT = "38270df17eec4bc66a488ef15c39e7ab7d923165fc5c200346c257d4af3b0687"
SHA_BIN = "ac4a738f0985159dd11c34c44cfe69eb44c7e68a7f94ac1292d28c2fcdd215f1"


def reconstruir():
    pasta = Path(__file__).resolve().parent
    origem = pasta / "csci_minima.txt"
    destino = pasta / "csci_reconstruida.bin"
    if origem.is_symlink() or not origem.is_file() or origem.stat().st_size != 150:
        raise ValueError("O arquivo csci_minima.txt deve ser um arquivo local de 150 bytes.")
    texto = origem.read_bytes()
    if sha256(texto).hexdigest() != SHA_TXT:
        raise ValueError("O texto mudou. Confira as tabulações e as quebras de linha LF.")
    imagem = texto.ljust(1_048_576, b"\0")
    if sha256(imagem).hexdigest() != SHA_BIN:
        raise ValueError("O resultado divergiu da referência. Nenhum arquivo foi escrito.")
    with destino.open("xb") as saida:
        saida.write(imagem)
    if destino.read_bytes() != imagem:
        raise OSError("A cópia criada não passou na releitura. Descarte-a.")
    print("Criado csci_reconstruida.bin, 1.048.576 bytes.")
    print("SHA-256", SHA_BIN)
    print("Esta comparação não verifica a compatibilidade do tablet.")


if __name__ == "__main__":
    try:
        reconstruir()
    except FileExistsError:
        sys.exit("csci_reconstruida.bin já existe. Use uma pasta nova para evitar sobrescrita.")
    except (ValueError, OSError) as erro:
        sys.exit(str(erro))
