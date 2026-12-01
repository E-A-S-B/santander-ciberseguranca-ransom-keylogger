"""
descriptografa.py - Reverte o ransomware_sim.py
Remove o sufixo .locked e apaga a nota de resgate.
"""

import argparse
import sys
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken

EXT = ".locked"


def main() -> None:
    ap = argparse.ArgumentParser(description="Descriptografa arquivos .locked")
    ap.add_argument("--pasta", default="arquivos_teste", help="pasta alvo")
    ap.add_argument("--chave", default="chave.key", help="arquivo da chave")
    args = ap.parse_args()

    pasta = Path(args.pasta).resolve()
    chave_path = Path(args.chave).resolve()

    if not chave_path.is_file():
        sys.exit(f"[!] Chave não encontrada: {chave_path}")
    if not pasta.is_dir():
        sys.exit(f"[!] Pasta não encontrada: {pasta}")

    fernet = Fernet(chave_path.read_bytes())

    alvos = sorted(pasta.rglob(f"*{EXT}"))
    if not alvos:
        print("[i] Nenhum arquivo .locked encontrado.")
        return

    ok = 0
    for arquivo in alvos:
        try:
            dados = fernet.decrypt(arquivo.read_bytes())
            destino = arquivo.with_suffix("")  # remove .locked
            destino.write_bytes(dados)
            arquivo.unlink()
            ok += 1
            print(f"    [v] {destino.relative_to(pasta)}")
        except InvalidToken:
            print(f"    [-] chave inválida para {arquivo.name}")
        except Exception as e:
            print(f"    [-] erro em {arquivo.name}: {e}")

    nota = pasta / "LEIA-ME.txt"
    if nota.exists():
        nota.unlink()

    print(f"\n[+] {ok}/{len(alvos)} arquivos restaurados.")


if __name__ == "__main__":
    main()