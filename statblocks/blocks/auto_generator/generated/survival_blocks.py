"""
Autor: George Silva Alves
Data: 23/03/2026
Descricao: Blocos auto-gerados a partir de funcoes do pacote R 'survival'.

Este arquivo eh gerado automaticamente. Se voce precisar alterar o comportamento, edite o gerador em 'blocks/auto_generator/r_block_generator.py'.
"""

from __future__ import annotations

# Importa o BaseBlock do StatBlocks.
from statblocks.core.base_block import BaseBlock


class SurvivalAaregBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'aareg'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "aareg"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("qrtol", "qrtol", tab="Parameters")
        self.add_text_input("nmin", "nmin", tab="Parameters")
        self.add_text_input("dfbeta", "dfbeta", tab="Parameters")
        self.add_text_input("taper", "taper", tab="Parameters")
        self.add_text_input("test", "test", tab="Parameters")
        self.add_text_input("cluster", "cluster", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'weights', 'subset', 'na.action', 'qrtol', 'nmin', 'dfbeta', 'taper', 'test', 'cluster', 'model', 'x', 'y']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "aareg(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalAeqsurvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'aeqSurv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "aeqSurv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("tolerance", "tolerance", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'tolerance']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "aeqSurv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalAgexactFitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'agexact.fit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "agexact.fit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("strata", "strata", tab="Parameters")
        self.add_text_input("offset", "offset", tab="Parameters")
        self.add_text_input("init", "init", tab="Parameters")
        self.add_text_input("control", "control", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("rownames", "rownames", tab="Parameters")
        self.add_text_input("resid", "resid", tab="Parameters")
        self.add_text_input("nocenter", "nocenter", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'strata', 'offset', 'init', 'control', 'weights', 'method', 'rownames', 'resid', 'nocenter']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "agexact.fit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalAgregFitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'agreg.fit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "agreg.fit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("strata", "strata", tab="Parameters")
        self.add_text_input("offset", "offset", tab="Parameters")
        self.add_text_input("init", "init", tab="Parameters")
        self.add_text_input("control", "control", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("rownames", "rownames", tab="Parameters")
        self.add_text_input("resid", "resid", tab="Parameters")
        self.add_text_input("nocenter", "nocenter", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'strata', 'offset', 'init', 'control', 'weights', 'method', 'rownames', 'resid', 'nocenter']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "agreg.fit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalAttrassignBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'attrassign'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "attrassign"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "attrassign(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalBasehazBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'basehaz'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "basehaz"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("fit", "fit", tab="Parameters")
        self.add_text_input("newdata", "newdata", tab="Parameters")
        self.add_text_input("centered", "centered", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['fit', 'newdata', 'centered']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "basehaz(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalBcloglogBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bcloglog'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "bcloglog"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("edge", "edge", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['edge']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "bcloglog(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalBlogBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'blog'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "blog"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("edge", "edge", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['edge']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "blog(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalBlogitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'blogit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "blogit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("edge", "edge", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['edge']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "blogit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalBprobitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bprobit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "bprobit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("edge", "edge", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['edge']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "bprobit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalBrierBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'brier'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "brier"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("fit", "fit", tab="Parameters")
        self.add_text_input("times", "times", tab="Parameters")
        self.add_text_input("newdata", "newdata", tab="Parameters")
        self.add_text_input("ties", "ties", tab="Parameters")
        self.add_text_input("detail", "detail", tab="Parameters")
        self.add_text_input("timefix", "timefix", tab="Parameters")
        self.add_text_input("efron", "efron", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['fit', 'times', 'newdata', 'ties', 'detail', 'timefix', 'efron']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "brier(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalCchBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cch'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cch"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("subcoh", "subcoh", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("stratum", "stratum", tab="Parameters")
        self.add_text_input("cohort.size", "cohort.size", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("robust", "robust", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'subcoh', 'id', 'stratum', 'cohort.size', 'method', 'robust']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "cch(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalCipoissonBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cipoisson'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cipoisson"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("k", "k", tab="Parameters")
        self.add_text_input("time", "time", tab="Parameters")
        self.add_text_input("p", "p", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['k', 'time', 'p', 'method']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "cipoisson(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalClogitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'clogit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "clogit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'weights', 'subset', 'na.action', 'method']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "clogit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalClusterBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cluster'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cluster"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "cluster(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalConcordanceBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'concordance'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "concordance"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "concordance(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalConcordancefitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'concordancefit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "concordancefit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("strata", "strata", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("ymin", "ymin", tab="Parameters")
        self.add_text_input("ymax", "ymax", tab="Parameters")
        self.add_text_input("timewt", "timewt", tab="Parameters")
        self.add_text_input("cluster", "cluster", tab="Parameters")
        self.add_text_input("influence", "influence", tab="Parameters")
        self.add_text_input("ranks", "ranks", tab="Parameters")
        self.add_text_input("reverse", "reverse", tab="Parameters")
        self.add_text_input("timefix", "timefix", tab="Parameters")
        self.add_text_input("keepstrata", "keepstrata", tab="Parameters")
        self.add_text_input("std.err", "std.err", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'x', 'strata', 'weights', 'ymin', 'ymax', 'timewt', 'cluster', 'influence', 'ranks', 'reverse', 'timefix', 'keepstrata', 'std.err']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "concordancefit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalCoxZphBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cox.zph'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cox.zph"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("fit", "fit", tab="Parameters")
        self.add_text_input("transform", "transform", tab="Parameters")
        self.add_text_input("terms", "terms", tab="Parameters")
        self.add_text_input("singledf", "singledf", tab="Parameters")
        self.add_text_input("global", "global", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['fit', 'transform', 'terms', 'singledf', 'global']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "cox.zph(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalCoxphBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'coxph'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "coxph"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("init", "init", tab="Parameters")
        self.add_text_input("control", "control", tab="Parameters")
        self.add_text_input("ties", "ties", tab="Parameters")
        self.add_text_input("singular.ok", "singular.ok", tab="Parameters")
        self.add_text_input("robust", "robust", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("tt", "tt", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("cluster", "cluster", tab="Parameters")
        self.add_text_input("istate", "istate", tab="Parameters")
        self.add_text_input("statedata", "statedata", tab="Parameters")
        self.add_text_input("nocenter", "nocenter", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'weights', 'subset', 'na.action', 'init', 'control', 'ties', 'singular.ok', 'robust', 'model', 'x', 'y', 'tt', 'method', 'id', 'cluster', 'istate', 'statedata', 'nocenter']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "coxph(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalCoxphControlBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'coxph.control'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "coxph.control"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("eps", "eps", tab="Parameters")
        self.add_text_input("toler.chol", "toler.chol", tab="Parameters")
        self.add_text_input("iter.max", "iter.max", tab="Parameters")
        self.add_text_input("toler.inf", "toler.inf", tab="Parameters")
        self.add_text_input("outer.max", "outer.max", tab="Parameters")
        self.add_text_input("timefix", "timefix", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['eps', 'toler.chol', 'iter.max', 'toler.inf', 'outer.max', 'timefix']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "coxph.control(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalCoxphDetailBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'coxph.detail'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "coxph.detail"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("riskmat", "riskmat", tab="Parameters")
        self.add_text_input("rorder", "rorder", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'riskmat', 'rorder']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "coxph.detail(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalCoxphFitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'coxph.fit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "coxph.fit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("strata", "strata", tab="Parameters")
        self.add_text_input("offset", "offset", tab="Parameters")
        self.add_text_input("init", "init", tab="Parameters")
        self.add_text_input("control", "control", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("rownames", "rownames", tab="Parameters")
        self.add_text_input("resid", "resid", tab="Parameters")
        self.add_text_input("nocenter", "nocenter", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'strata', 'offset', 'init', 'control', 'weights', 'method', 'rownames', 'resid', 'nocenter']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "coxph.fit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalCoxphWtestBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'coxph.wtest'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "coxph.wtest"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("var", "var", tab="Parameters")
        self.add_text_input("b", "b", tab="Parameters")
        self.add_text_input("toler.chol", "toler.chol", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['var', 'b', 'toler.chol']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "coxph.wtest(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalCoxsurvFitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'coxsurv.fit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "coxsurv.fit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("ctype", "ctype", tab="Parameters")
        self.add_text_input("stype", "stype", tab="Parameters")
        self.add_text_input("se.fit", "se.fit", tab="Parameters")
        self.add_text_input("varmat", "varmat", tab="Parameters")
        self.add_text_input("cluster", "cluster", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("wt", "wt", tab="Parameters")
        self.add_text_input("risk", "risk", tab="Parameters")
        self.add_text_input("position", "position", tab="Parameters")
        self.add_text_input("strata", "strata", tab="Parameters")
        self.add_text_input("oldid", "oldid", tab="Parameters")
        self.add_text_input("y2", "y2", tab="Parameters")
        self.add_text_input("x2", "x2", tab="Parameters")
        self.add_text_input("risk2", "risk2", tab="Parameters")
        self.add_text_input("strata2", "strata2", tab="Parameters")
        self.add_text_input("id2", "id2", tab="Parameters")
        self.add_text_input("unlist", "unlist", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['ctype', 'stype', 'se.fit', 'varmat', 'cluster', 'y', 'x', 'wt', 'risk', 'position', 'strata', 'oldid', 'y2', 'x2', 'risk2', 'strata2', 'id2', 'unlist']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "coxsurv.fit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalDsurvregBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dsurvreg'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dsurvreg"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("mean", "mean", tab="Parameters")
        self.add_text_input("scale", "scale", tab="Parameters")
        self.add_text_input("distribution", "distribution", tab="Parameters")
        self.add_text_input("parms", "parms", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'mean', 'scale', 'distribution', 'parms']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dsurvreg(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalFinegrayBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'finegray'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "finegray"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("etype", "etype", tab="Parameters")
        self.add_text_input("prefix", "prefix", tab="Parameters")
        self.add_text_input("count", "count", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("timefix", "timefix", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'weights', 'subset', 'na.action', 'etype', 'prefix', 'count', 'id', 'timefix']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "finegray(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalFormatSurvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'format.Surv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "format.Surv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "format.Surv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalFrailtyBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'frailty'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "frailty"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("distribution", "distribution", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'distribution']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "frailty(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalFrailtyGammaBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'frailty.gamma'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "frailty.gamma"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("sparse", "sparse", tab="Parameters")
        self.add_text_input("theta", "theta", tab="Parameters")
        self.add_text_input("df", "df", tab="Parameters")
        self.add_text_input("eps", "eps", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'sparse', 'theta', 'df', 'eps', 'method']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "frailty.gamma(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalFrailtyGaussianBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'frailty.gaussian'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "frailty.gaussian"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("sparse", "sparse", tab="Parameters")
        self.add_text_input("theta", "theta", tab="Parameters")
        self.add_text_input("df", "df", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'sparse', 'theta', 'df', 'method']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "frailty.gaussian(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalFrailtyTBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'frailty.t'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "frailty.t"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("sparse", "sparse", tab="Parameters")
        self.add_text_input("theta", "theta", tab="Parameters")
        self.add_text_input("df", "df", tab="Parameters")
        self.add_text_input("eps", "eps", tab="Parameters")
        self.add_text_input("tdf", "tdf", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'sparse', 'theta', 'df', 'eps', 'tdf', 'method']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "frailty.t(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalFromtimelineBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'fromtimeline'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "fromtimeline"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("istate", "istate", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'id', 'istate']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "fromtimeline(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalIsNaSurvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'is.na.Surv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "is.na.Surv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "is.na.Surv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalIsRatetableBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'is.ratetable'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "is.ratetable"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'verbose']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "is.ratetable(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalIsSurvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'is.Surv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "is.Surv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "is.Surv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalMatchRatetableBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'match.ratetable'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "match.ratetable"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("R", "R", tab="Parameters")
        self.add_text_input("ratetable", "ratetable", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['R', 'ratetable']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "match.ratetable(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalNeardateBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'neardate'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "neardate"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("id1", "id1", tab="Parameters")
        self.add_text_input("id2", "id2", tab="Parameters")
        self.add_text_input("y1", "y1", tab="Parameters")
        self.add_text_input("y2", "y2", tab="Parameters")
        self.add_text_input("best", "best", tab="Parameters")
        self.add_text_input("nomatch", "nomatch", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['id1', 'id2', 'y1', 'y2', 'best', 'nomatch']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "neardate(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalNskBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'nsk'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "nsk"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("df", "df", tab="Parameters")
        self.add_text_input("knots", "knots", tab="Parameters")
        self.add_text_input("intercept", "intercept", tab="Parameters")
        self.add_text_input("b", "b", tab="Parameters")
        self.add_text_input("Boundary.knots", "Boundary.knots", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'df', 'knots', 'intercept', 'b', 'Boundary.knots']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "nsk(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalPseudoBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'pseudo'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "pseudo"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("fit", "fit", tab="Parameters")
        self.add_text_input("times", "times", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("collapse", "collapse", tab="Parameters")
        self.add_text_input("data.frame", "data.frame", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['fit', 'times', 'type', 'collapse', 'data.frame']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "pseudo(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalPsplineBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'pspline'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "pspline"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("df", "df", tab="Parameters")
        self.add_text_input("theta", "theta", tab="Parameters")
        self.add_text_input("nterm", "nterm", tab="Parameters")
        self.add_text_input("degree", "degree", tab="Parameters")
        self.add_text_input("eps", "eps", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("Boundary.knots", "Boundary.knots", tab="Parameters")
        self.add_text_input("intercept", "intercept", tab="Parameters")
        self.add_text_input("penalty", "penalty", tab="Parameters")
        self.add_text_input("combine", "combine", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'df', 'theta', 'nterm', 'degree', 'eps', 'method', 'Boundary.knots', 'intercept', 'penalty', 'combine']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "pspline(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalPsurvregBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'psurvreg'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "psurvreg"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("q", "q", tab="Parameters")
        self.add_text_input("mean", "mean", tab="Parameters")
        self.add_text_input("scale", "scale", tab="Parameters")
        self.add_text_input("distribution", "distribution", tab="Parameters")
        self.add_text_input("parms", "parms", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['q', 'mean', 'scale', 'distribution', 'parms']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "psurvreg(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalPyearsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'pyears'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "pyears"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("rmap", "rmap", tab="Parameters")
        self.add_text_input("ratetable", "ratetable", tab="Parameters")
        self.add_text_input("scale", "scale", tab="Parameters")
        self.add_text_input("expect", "expect", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("data.frame", "data.frame", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'weights', 'subset', 'na.action', 'rmap', 'ratetable', 'scale', 'expect', 'model', 'x', 'y', 'data.frame']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "pyears(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalQsurvregBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'qsurvreg'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "qsurvreg"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("p", "p", tab="Parameters")
        self.add_text_input("mean", "mean", tab="Parameters")
        self.add_text_input("scale", "scale", tab="Parameters")
        self.add_text_input("distribution", "distribution", tab="Parameters")
        self.add_text_input("parms", "parms", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['p', 'mean', 'scale', 'distribution', 'parms']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "qsurvreg(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalRatetableBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'ratetable'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "ratetable"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in []:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "ratetable(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalRatetabledateBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'ratetableDate'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "ratetableDate"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "ratetableDate(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalRidgeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'ridge'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "ridge"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("theta", "theta", tab="Parameters")
        self.add_text_input("df", "df", tab="Parameters")
        self.add_text_input("eps", "eps", tab="Parameters")
        self.add_text_input("scale", "scale", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['theta', 'df', 'eps', 'scale']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "ridge(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalRoystonBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'royston'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "royston"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("fit", "fit", tab="Parameters")
        self.add_text_input("newdata", "newdata", tab="Parameters")
        self.add_text_input("ties", "ties", tab="Parameters")
        self.add_text_input("adjust", "adjust", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['fit', 'newdata', 'ties', 'adjust']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "royston(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalRsurvregBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rsurvreg'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rsurvreg"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("mean", "mean", tab="Parameters")
        self.add_text_input("scale", "scale", tab="Parameters")
        self.add_text_input("distribution", "distribution", tab="Parameters")
        self.add_text_input("parms", "parms", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'mean', 'scale', 'distribution', 'parms']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "rsurvreg(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalRttrightBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rttright'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rttright"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("times", "times", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("timefix", "timefix", tab="Parameters")
        self.add_text_input("renorm", "renorm", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'weights', 'subset', 'na.action', 'times', 'id', 'timefix', 'renorm']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "rttright(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalStatefigBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'statefig'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "statefig"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("layout", "layout", tab="Parameters")
        self.add_text_input("connect", "connect", tab="Parameters")
        self.add_text_input("margin", "margin", tab="Parameters")
        self.add_text_input("box", "box", tab="Parameters")
        self.add_text_input("cex", "cex", text='1', tab="Parameters")
        self.add_text_input("col", "col", text='"blue"', tab="Parameters")
        self.add_text_input("lwd", "lwd", text='1', tab="Parameters")
        self.add_text_input("lty", "lty", text='1', tab="Parameters")
        self.add_text_input("bcol", "bcol", tab="Parameters")
        self.add_text_input("acol", "acol", tab="Parameters")
        self.add_text_input("alwd", "alwd", tab="Parameters")
        self.add_text_input("alty", "alty", tab="Parameters")
        self.add_text_input("offset", "offset", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['layout', 'connect', 'margin', 'box', 'cex', 'col', 'lwd', 'lty', 'bcol', 'acol', 'alwd', 'alty', 'offset']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "statefig(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalStrataBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'strata'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "strata"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("na.group", "na.group", tab="Parameters")
        self.add_text_input("shortlabel", "shortlabel", tab="Parameters")
        self.add_text_input("sep", "sep", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['na.group', 'shortlabel', 'sep']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "strata(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'Surv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "Surv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("time", "time", tab="Parameters")
        self.add_text_input("time2", "time2", tab="Parameters")
        self.add_text_input("event", "event", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("origin", "origin", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['time', 'time2', 'event', 'type', 'origin']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "Surv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurv2Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'Surv2'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "Surv2"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("time", "time", tab="Parameters")
        self.add_text_input("event", "event", tab="Parameters")
        self.add_text_input("repeated", "repeated", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['time', 'event', 'repeated']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "Surv2(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurv2dataBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'Surv2data'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "Surv2data"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'subset', 'id']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "Surv2data(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvcheckBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survcheck'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survcheck"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("istate", "istate", tab="Parameters")
        self.add_text_input("istate0", "istate0", tab="Parameters")
        self.add_text_input("timefix", "timefix", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'subset', 'na.action', 'id', 'istate', 'istate0', 'timefix']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survcheck(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvconcordanceBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survConcordance'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survConcordance"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'weights', 'subset', 'na.action']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survConcordance(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvconcordanceFitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survConcordance.fit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survConcordance.fit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("strata", "strata", tab="Parameters")
        self.add_text_input("weight", "weight", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'x', 'strata', 'weight']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survConcordance.fit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvcondenseBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survcondense'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survcondense"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("start", "start", tab="Parameters")
        self.add_text_input("end", "end", tab="Parameters")
        self.add_text_input("event", "event", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'subset', 'weights', 'na.action', 'id', 'start', 'end', 'event']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survcondense(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvdiffBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survdiff'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survdiff"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("rho", "rho", tab="Parameters")
        self.add_text_input("timefix", "timefix", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'subset', 'na.action', 'rho', 'timefix']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survdiff(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvexpBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survexp'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survexp"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("rmap", "rmap", tab="Parameters")
        self.add_text_input("times", "times", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("cohort", "cohort", tab="Parameters")
        self.add_text_input("conditional", "conditional", tab="Parameters")
        self.add_text_input("ratetable", "ratetable", tab="Parameters")
        self.add_text_input("scale", "scale", tab="Parameters")
        self.add_text_input("se.fit", "se.fit", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'weights', 'subset', 'na.action', 'rmap', 'times', 'method', 'cohort', 'conditional', 'ratetable', 'scale', 'se.fit', 'model', 'x', 'y']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survexp(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvfitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survfit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survfit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survfit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvfitFormulaBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survfit.formula'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survfit.formula"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("stype", "stype", tab="Parameters")
        self.add_text_input("ctype", "ctype", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("cluster", "cluster", tab="Parameters")
        self.add_text_input("robust", "robust", tab="Parameters")
        self.add_text_input("istate", "istate", tab="Parameters")
        self.add_text_input("timefix", "timefix", tab="Parameters")
        self.add_text_input("etype", "etype", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")
        self.add_text_input("error", "error", tab="Parameters")
        self.add_text_input("entry", "entry", tab="Parameters")
        self.add_text_input("time0", "time0", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'weights', 'subset', 'na.action', 'stype', 'ctype', 'id', 'cluster', 'robust', 'istate', 'timefix', 'etype', 'model', 'error', 'entry', 'time0']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survfit.formula(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvfit0Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survfit0'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survfit0"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survfit0(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvfitcoxphFitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survfitcoxph.fit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survfitcoxph.fit"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("wt", "wt", tab="Parameters")
        self.add_text_input("x2", "x2", tab="Parameters")
        self.add_text_input("risk", "risk", tab="Parameters")
        self.add_text_input("newrisk", "newrisk", tab="Parameters")
        self.add_text_input("strata", "strata", tab="Parameters")
        self.add_text_input("se.fit", "se.fit", tab="Parameters")
        self.add_text_input("survtype", "survtype", tab="Parameters")
        self.add_text_input("vartype", "vartype", tab="Parameters")
        self.add_text_input("varmat", "varmat", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("y2", "y2", tab="Parameters")
        self.add_text_input("strata2", "strata2", tab="Parameters")
        self.add_text_input("unlist", "unlist", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'x', 'wt', 'x2', 'risk', 'newrisk', 'strata', 'se.fit', 'survtype', 'vartype', 'varmat', 'id', 'y2', 'strata2', 'unlist']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survfitcoxph.fit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvfitkmBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survfitKM'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survfitKM"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("stype", "stype", tab="Parameters")
        self.add_text_input("ctype", "ctype", tab="Parameters")
        self.add_text_input("se.fit", "se.fit", tab="Parameters")
        self.add_text_input("conf.int", "conf.int", tab="Parameters")
        self.add_text_input("conf.type", "conf.type", tab="Parameters")
        self.add_text_input("conf.lower", "conf.lower", tab="Parameters")
        self.add_text_input("start.time", "start.time", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("cluster", "cluster", tab="Parameters")
        self.add_text_input("robust", "robust", tab="Parameters")
        self.add_text_input("influence", "influence", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("entry", "entry", tab="Parameters")
        self.add_text_input("time0", "time0", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'weights', 'stype', 'ctype', 'se.fit', 'conf.int', 'conf.type', 'conf.lower', 'start.time', 'id', 'cluster', 'robust', 'influence', 'type', 'entry', 'time0']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survfitKM(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvobrienBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survobrien'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survobrien"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("transform", "transform", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'subset', 'na.action', 'transform']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survobrien(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvpenalFitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survpenal.fit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survpenal.fit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("offset", "offset", tab="Parameters")
        self.add_text_input("init", "init", tab="Parameters")
        self.add_text_input("controlvals", "controlvals", tab="Parameters")
        self.add_text_input("dist", "dist", tab="Parameters")
        self.add_text_input("scale", "scale", tab="Parameters")
        self.add_text_input("nstrat", "nstrat", tab="Parameters")
        self.add_text_input("strata", "strata", tab="Parameters")
        self.add_text_input("pcols", "pcols", tab="Parameters")
        self.add_text_input("pattr", "pattr", tab="Parameters")
        self.add_text_input("assign", "assign", tab="Parameters")
        self.add_text_input("parms", "parms", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'weights', 'offset', 'init', 'controlvals', 'dist', 'scale', 'nstrat', 'strata', 'pcols', 'pattr', 'assign', 'parms']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survpenal.fit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvregBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survreg'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survreg"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("dist", "dist", tab="Parameters")
        self.add_text_input("init", "init", tab="Parameters")
        self.add_text_input("scale", "scale", tab="Parameters")
        self.add_text_input("control", "control", tab="Parameters")
        self.add_text_input("parms", "parms", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("robust", "robust", tab="Parameters")
        self.add_text_input("cluster", "cluster", tab="Parameters")
        self.add_text_input("score", "score", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'weights', 'subset', 'na.action', 'dist', 'init', 'scale', 'control', 'parms', 'model', 'x', 'y', 'robust', 'cluster', 'score']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survreg(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvregControlBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survreg.control'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survreg.control"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("maxiter", "maxiter", tab="Parameters")
        self.add_text_input("rel.tolerance", "rel.tolerance", tab="Parameters")
        self.add_text_input("toler.chol", "toler.chol", tab="Parameters")
        self.add_text_input("iter.max", "iter.max", tab="Parameters")
        self.add_text_input("debug", "debug", tab="Parameters")
        self.add_text_input("outer.max", "outer.max", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['maxiter', 'rel.tolerance', 'toler.chol', 'iter.max', 'debug', 'outer.max']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survreg.control(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvregFitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survreg.fit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survreg.fit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("offset", "offset", tab="Parameters")
        self.add_text_input("init", "init", tab="Parameters")
        self.add_text_input("controlvals", "controlvals", tab="Parameters")
        self.add_text_input("dist", "dist", tab="Parameters")
        self.add_text_input("scale", "scale", tab="Parameters")
        self.add_text_input("nstrat", "nstrat", tab="Parameters")
        self.add_text_input("strata", "strata", tab="Parameters")
        self.add_text_input("parms", "parms", tab="Parameters")
        self.add_text_input("assign", "assign", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'weights', 'offset', 'init', 'controlvals', 'dist', 'scale', 'nstrat', 'strata', 'parms', 'assign']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survreg.fit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvregdtestBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survregDtest'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survregDtest"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("dlist", "dlist", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['dlist', 'verbose']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survregDtest(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalSurvsplitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'survSplit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "survSplit"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("cut", "cut", tab="Parameters")
        self.add_text_input("start", "start", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("zero", "zero", tab="Parameters")
        self.add_text_input("episode", "episode", tab="Parameters")
        self.add_text_input("end", "end", tab="Parameters")
        self.add_text_input("event", "event", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'subset', 'na.action', 'cut', 'start', 'id', 'zero', 'episode', 'end', 'event']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "survSplit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalTcutBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'tcut'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "tcut"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("breaks", "breaks", tab="Parameters")
        self.add_text_input("labels", "labels", tab="Parameters")
        self.add_text_input("scale", "scale", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'breaks', 'labels', 'scale']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "tcut(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalTmergeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'tmerge'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "tmerge"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("data1", "data1", tab="Parameters")
        self.add_text_input("data2", "data2", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("tstart", "tstart", tab="Parameters")
        self.add_text_input("tstop", "tstop", tab="Parameters")
        self.add_text_input("options", "options", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data1', 'data2', 'id', 'tstart', 'tstop', 'options']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "tmerge(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalTotimelineBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'totimeline'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "totimeline"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("istate", "istate", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'id', 'istate']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "totimeline(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalUntangleSpecialsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'untangle.specials'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "untangle.specials"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("tt", "tt", tab="Parameters")
        self.add_text_input("special", "special", tab="Parameters")
        self.add_text_input("order", "order", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['tt', 'special', 'order']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "untangle.specials(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalYatesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'yates'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "yates"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("fit", "fit", tab="Parameters")
        self.add_text_input("term", "term", tab="Parameters")
        self.add_text_input("population", "population", tab="Parameters")
        self.add_text_input("levels", "levels", tab="Parameters")
        self.add_text_input("test", "test", tab="Parameters")
        self.add_text_input("predict", "predict", tab="Parameters")
        self.add_text_input("options", "options", tab="Parameters")
        self.add_text_input("nsim", "nsim", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['fit', 'term', 'population', 'levels', 'test', 'predict', 'options', 'nsim', 'method']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "yates(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class SurvivalYatesSetupBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'yates_setup'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "yates_setup"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("fit", "fit", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['fit']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "yates_setup(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"