"""
Autor: George Silva Alves
Data: 18/03/2026
Descricao: Instala pacotes R essenciais dentro do bundle portavel do BGR.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import os
from pathlib import Path


PACOTES_ESSENCIAIS = [
    "readxl",
    "jsonlite",
    "DBI",
    "RSQLite",
    "httr",
    "dplyr",
    "tidyr",
    "ggplot2",
]

PACOTES_OPCIONAIS = [
    "googlesheets4",
    "vegan",
    "lme4",
]


def main() -> int:
    if len(sys.argv) != 3:
        print("Uso: install_bundled_r_packages.py <rscript> <destino_lib>")
        return 2

    rscript_path = Path(sys.argv[1]).resolve()
    destino_lib = Path(sys.argv[2]).resolve()

    if not rscript_path.exists():
        print(f"Rscript nao encontrado: {rscript_path}")
        return 2

    destino_lib.mkdir(parents=True, exist_ok=True)

    vetor_pacotes_essenciais = ", ".join(f'"{pkg}"' for pkg in PACOTES_ESSENCIAIS)
    vetor_pacotes_opcionais = ", ".join(f'"{pkg}"' for pkg in PACOTES_OPCIONAIS)
    script_r = f"""
options(repos = c(CRAN = "https://cloud.r-project.org"))
options(timeout = 600)
if (.Platform$OS.type == "windows") {{
  options(download.file.method = "wininet")
}}
destino <- normalizePath(commandArgs(trailingOnly = TRUE)[1], winslash = "/", mustWork = FALSE)
dir.create(destino, recursive = TRUE, showWarnings = FALSE)
.libPaths(unique(c(destino, .libPaths())))
pacotes_essenciais <- c({vetor_pacotes_essenciais})
pacotes_opcionais <- c({vetor_pacotes_opcionais})

instalar_com_retentativa <- function(pacotes, tentativas = 3) {{
  faltantes <- pacotes[vapply(pacotes, requireNamespace, logical(1), quietly = TRUE) == FALSE]
  if (length(faltantes) == 0) {{
    return(character(0))
  }}
  for (tentativa in seq_len(tentativas)) {{
    try(
      install.packages(
        faltantes,
        lib = destino,
        dependencies = c("Depends", "Imports", "LinkingTo"),
        type = "binary"
      ),
      silent = TRUE
    )
    faltantes <- pacotes[vapply(pacotes, requireNamespace, logical(1), quietly = TRUE) == FALSE]
    if (length(faltantes) == 0) {{
      break
    }}
    Sys.sleep(2)
  }}
  faltantes
}}

ainda_essenciais <- instalar_com_retentativa(pacotes_essenciais, tentativas = 4)
ainda_opcionais <- instalar_com_retentativa(pacotes_opcionais, tentativas = 2)

if (length(ainda_opcionais) > 0) {{
  message("PACOTES_OPCIONAIS_AUSENTES: ", paste(ainda_opcionais, collapse = ","))
}}
if (length(ainda_essenciais) > 0) {{
  stop(paste(ainda_essenciais, collapse = ","))
}}
"""

    with tempfile.NamedTemporaryFile("w", suffix=".R", encoding="utf-8", delete=False) as handle:
        handle.write(script_r)
        script_path = Path(handle.name)

    env = dict(os.environ)
    env["R_LIBS_USER"] = str(destino_lib)

    try:
        result = subprocess.run(
            [str(rscript_path), str(script_path), str(destino_lib)],
            capture_output=True,
            text=True,
            env=env,
            timeout=7200,
            check=False,
        )
    finally:
        script_path.unlink(missing_ok=True)

    if result.stdout.strip():
        print(result.stdout.strip())
    if result.stderr.strip():
        print(result.stderr.strip(), file=sys.stderr)

    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
