"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Perfilamento de datasets para o assistente (secao 2.6).
"""

from __future__ import annotations

import pandas as pd


class DataProfiler:
    """Calcula perfil estatistico basico para orientar sugestoes."""

    def profile(self, df: pd.DataFrame) -> dict:
        """Retorna resumo com tipos, missing, outliers e correlacoes."""
        resumo: dict[str, object] = {
            "linhas": int(len(df)),
            "colunas": int(len(df.columns)),
            "numericas": [],
            "categoricas": [],
            "missing": {},
            "outliers": {},
            "correlacoes_fortes": [],
        }
        if df.empty:
            return resumo

        numericas: list[str] = []
        categoricas: list[str] = []
        missing: dict[str, int] = {}
        outliers: dict[str, int] = {}

        for col in df.columns:
            col_name = str(col)
            series = df[col]
            missing[col_name] = int(series.isna().sum())
            if pd.api.types.is_numeric_dtype(series):
                numericas.append(col_name)
                q1 = series.quantile(0.25)
                q3 = series.quantile(0.75)
                iqr = q3 - q1
                low = q1 - 1.5 * iqr
                high = q3 + 1.5 * iqr
                n_out = int(((series < low) | (series > high)).sum())
                outliers[col_name] = max(n_out, 0)
            else:
                categoricas.append(col_name)

        resumo["numericas"] = numericas
        resumo["categoricas"] = categoricas
        resumo["missing"] = missing
        resumo["outliers"] = outliers

        if len(numericas) >= 2:
            corr = df[numericas].corr(numeric_only=True)
            fortes: list[str] = []
            for i, c1 in enumerate(numericas):
                for c2 in numericas[i + 1 :]:
                    val = corr.loc[c1, c2]
                    if pd.notna(val) and abs(float(val)) >= 0.7:
                        fortes.append(f"{c1}~{c2}: {float(val):.3f}")
            resumo["correlacoes_fortes"] = fortes

        return resumo
