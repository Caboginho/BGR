"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Motor inicial de sugestoes e diagnostico (secao 2.6).

Observacao:
- Esta primeira fase usa regras + string matching.
- O design prepara evolucao futura para IA generativa/OpenAI.
"""

from __future__ import annotations

import re


class SuggestionEngine:
    """Motor de sugestoes semanticas para usuarios nao programadores."""

    def __init__(self) -> None:
        # Mapeia intencoes para blocos recomendados.
        self._intent_map = {
            "comparar grupos": ["ANOVA", "Box Plot", "T-Test"],
            "diferenca entre grupos": ["ANOVA", "T-Test", "Violin Plot"],
            "correlacao": ["Correlation", "Scatter Plot", "Linear Regression"],
            "tendencia": ["Line Plot", "Linear Regression", "Time Series"],
            "proporcao": ["Pie Chart", "Bar Chart", "Chi-Square"],
            "distribuicao": ["Histogram", "Density Plot", "Descriptive Stats"],
            "multivariado": ["PCA", "Pairs Plot", "Heatmap", "K-Means"],
            "cluster": ["K-Means", "PCA", "Heatmap"],
            "serie temporal": ["Time Series", "Line Plot", "Descriptive Stats"],
        }

        # Sinonimos simples para ampliar busca semantica.
        self._aliases = {
            "regressao": "correlacao",
            "regression": "correlacao",
            "box": "comparar grupos",
            "anova": "comparar grupos",
            "ttest": "comparar grupos",
            "pizza": "proporcao",
            "percentual": "proporcao",
            "densidade": "distribuicao",
            "heatmap": "multivariado",
            "kmeans": "cluster",
        }

    def sugestoes_semanticas(self, texto: str) -> list[str]:
        """Retorna sugestoes por texto livre."""
        query = (texto or "").strip().lower()
        if not query:
            return []

        blocos: list[str] = []

        # Match direto por intencao.
        for intent, recs in self._intent_map.items():
            if intent in query:
                blocos.extend(recs)

        # Match por alias/palavra-chave.
        tokens = re.split(r"[^a-zA-Z0-9_]+", query)
        for tk in tokens:
            if not tk:
                continue
            intent = self._aliases.get(tk)
            if intent and intent in self._intent_map:
                blocos.extend(self._intent_map[intent])

        # Fallback textual simples.
        if "box" in query:
            blocos.extend(["Box Plot", "ANOVA"])
        if "regress" in query:
            blocos.extend(["Linear Regression", "Scatter Plot"])

        # Remove duplicatas preservando ordem.
        vistos: set[str] = set()
        out: list[str] = []
        for b in blocos:
            if b not in vistos:
                vistos.add(b)
                out.append(b)
        return out

    def sugestoes_por_perfil(self, perfil: dict) -> list[str]:
        """Sugestoes baseadas no perfil de colunas (numericas/categoricas)."""
        numericas = list(perfil.get("numericas", []))
        categoricas = list(perfil.get("categoricas", []))
        sugestoes: list[str] = []

        if len(numericas) >= 1:
            sugestoes.extend(["Histogram", "Density Plot", "Descriptive Stats"])
        if len(numericas) >= 2:
            sugestoes.extend(["Scatter Plot", "Linear Regression", "Correlation"])
        if len(numericas) >= 3:
            sugestoes.extend(["PCA", "Pairs Plot", "Heatmap", "K-Means"])
        if len(numericas) >= 1 and len(categoricas) >= 1:
            sugestoes.extend(["Box Plot", "ANOVA", "T-Test", "Violin Plot"])
        if len(categoricas) >= 2:
            sugestoes.extend(["Chi-Square", "Bar Chart"])
        if len(categoricas) >= 1 and not numericas:
            sugestoes.extend(["Pie Chart", "Bar Chart"])

        # Remove duplicatas mantendo ordem.
        vistos: set[str] = set()
        out: list[str] = []
        for s in sugestoes:
            if s not in vistos:
                vistos.add(s)
                out.append(s)
        return out

    def explicar_resultado_pvalor(self, pvalor: float, alpha: float = 0.05) -> str:
        """Explicacao didatica simples de p-valor."""
        if pvalor < alpha:
            return (
                f"p-value = {pvalor:.4g}. Ha evidencia estatistica de diferenca "
                f"entre grupos no nivel de {alpha:.0%}."
            )
        return (
            f"p-value = {pvalor:.4g}. Nao ha evidencia suficiente de diferenca "
            f"entre grupos no nivel de {alpha:.0%}."
        )

    def diagnosticar_erro(self, mensagem: str) -> str:
        """Traduz erros tecnicos em orientacao pratica para o usuario."""
        msg = (mensagem or "").lower()
        if "cannot open the connection" in msg:
            return (
                "Arquivo nao encontrado no caminho informado. Use caminhos relativos como "
                "'data/arquivo.csv' ou selecione um arquivo existente."
            )
        if "object" in msg and "not found" in msg:
            return (
                "Uma coluna/objeto nao existe no contexto atual do pipeline. "
                "Revise nomes de colunas apos blocos de Select/Pivot/Mutate."
            )
        if "need finite 'xlim' values" in msg or "nas introduced by coercion" in msg:
            return (
                "O grafico recebeu dados nao numericos para eixo numerico. "
                "Escolha colunas numericas para X/Y."
            )
        if "invalid type (null)" in msg:
            return (
                "A formula usa coluna ausente ou nula no contexto atual. "
                "Verifique o bloco anterior e os nomes em Formula."
            )
        return ""

    def sugerir_pipeline_por_objetivo(self, objetivo: str, perfil: dict | None = None) -> list[str]:
        """Sugere pipelines completos com base no objetivo do usuario."""
        texto = (objetivo or "").strip().lower()
        if not texto:
            return []

        templates: list[str] = []
        if "comparar" in texto and "grupo" in texto:
            templates.append("Load CSV -> Select Columns -> ANOVA -> Box Plot")
            templates.append("Load CSV -> Select Columns -> T-Test -> Violin Plot")
        if "correl" in texto or "regress" in texto:
            templates.append("Load CSV -> Select Columns -> Correlation -> Scatter Plot")
            templates.append("Load CSV -> Select Columns -> Linear Regression -> Scatter Plot")
        if "distrib" in texto or "densidade" in texto:
            templates.append("Load CSV -> Remove NA -> Histogram -> Density Plot")
        if "propor" in texto or "percentual" in texto:
            templates.append("Load CSV -> Group By -> Bar Chart -> Pie Chart")
        if "multivari" in texto or "muitas colunas" in texto:
            templates.append("Load CSV -> Select Columns -> PCA -> Heatmap")
            templates.append("Load CSV -> Select Columns -> K-Means -> Pairs Plot")

        # Ajuste fino por perfil de dados, quando houver.
        if perfil:
            numericas = list(perfil.get("numericas", []))
            categoricas = list(perfil.get("categoricas", []))
            if len(numericas) >= 2 and len(categoricas) >= 1:
                templates.append("Load CSV -> Select Columns -> ANOVA -> Box Plot")
            if len(numericas) >= 3:
                templates.append("Load CSV -> Select Columns -> Correlation -> Heatmap")

        # Remove duplicatas preservando ordem.
        vistos: set[str] = set()
        out: list[str] = []
        for t in templates:
            if t not in vistos:
                vistos.add(t)
                out.append(t)
        return out

    def extrair_pvalues(self, texto: str) -> list[float]:
        """Extrai p-values de logs de saida do R."""
        if not texto:
            return []
        pvalues: list[float] = []
        padroes = [
            r"p-value\s*[:=]\s*([0-9]*\.?[0-9]+(?:e[-+]?\d+)?)",
            r"Pr\(>F\)\s*[:=]?\s*([0-9]*\.?[0-9]+(?:e[-+]?\d+)?)",
            r"Pr\(>\|t\|\)\s*[:=]?\s*([0-9]*\.?[0-9]+(?:e[-+]?\d+)?)",
        ]
        for padrao in padroes:
            for m in re.findall(padrao, texto, flags=re.IGNORECASE):
                try:
                    p = float(str(m))
                    pvalues.append(p)
                except ValueError:
                    continue
        return pvalues

    def explicar_resultados_estatisticos(self, texto: str) -> str:
        """Gera texto didatico a partir de p-values encontrados nos logs."""
        pvalues = self.extrair_pvalues(texto)
        if not pvalues:
            return ""
        linhas = ["Interpretação estatística automática:"]
        for idx, p in enumerate(pvalues[:5], start=1):
            linhas.append(f"- Resultado {idx}: {self.explicar_resultado_pvalor(p)}")
        if len(pvalues) > 5:
            linhas.append(f"- Mais {len(pvalues) - 5} p-values detectados.")
        return "\n".join(linhas)
