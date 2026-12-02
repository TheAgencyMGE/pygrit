"""Runner CLI — roda os testes de um diretório e sai com código de saída
refletindo o resultado.

    pygrit                     # todos os testes em "." (padrão)
    pygrit caminho/para/tests  # testes em um diretório específico

Sem dependências: apenas os módulos ``pygrit`` (próprios) + stdlib.
"""

from __future__ import annotations

import sys
from pathlib import Path

from pygrit.all_tests import discover
from pygrit.test_lab.lab import Summary, TestLab


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    root = Path(args[0]) if args else Path(".")
    cases = discover(root=root)

    lab = TestLab(cases)
    summary = lab.run()

    print(summary.text)
    for failure in summary.failures:
        print(f"  FAILED {failure.name}: {failure.error}")

    return summary.exit_code


if __name__ == "__main__":
    raise SystemExit(main())
