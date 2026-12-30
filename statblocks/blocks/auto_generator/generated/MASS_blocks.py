"""
Autor: George Silva Alves
Data: 23/03/2026
Descricao: Blocos auto-gerados a partir de funcoes do pacote R 'MASS'.

Este arquivo eh gerado automaticamente. Se voce precisar alterar o comportamento, edite o gerador em 'blocks/auto_generator/r_block_generator.py'.
"""

from __future__ import annotations

# Importa o BaseBlock do StatBlocks.
from statblocks.core.base_block import BaseBlock


class MassAddtermBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'addterm'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "addterm"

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
        chamada = "addterm(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassAreaBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'area'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "area"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("f", "f", tab="Parameters")
        self.add_text_input("a", "a", tab="Parameters")
        self.add_text_input("b", "b", tab="Parameters")
        self.add_text_input("fa", "fa", tab="Parameters")
        self.add_text_input("fb", "fb", tab="Parameters")
        self.add_text_input("limit", "limit", tab="Parameters")
        self.add_text_input("eps", "eps", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['f', 'a', 'b', 'fa', 'fb', 'limit', 'eps']:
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
        chamada = "area(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassAsFractionsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'as.fractions'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "as.fractions"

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
        chamada = "as.fractions(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassBandwidthNrdBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bandwidth.nrd'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "bandwidth.nrd"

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
        chamada = "bandwidth.nrd(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassBcvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bcv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "bcv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("nb", "nb", tab="Parameters")
        self.add_text_input("lower", "lower", tab="Parameters")
        self.add_text_input("upper", "upper", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'nb', 'lower', 'upper']:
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
        chamada = "bcv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassBoxcoxBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'boxcox'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "boxcox"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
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
        chamada = "boxcox(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class MassCon2trBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'con2tr'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "con2tr"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("obj", "obj", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['obj']:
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
        chamada = "con2tr(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassContrSdifBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'contr.sdif'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "contr.sdif"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("contrasts", "contrasts", tab="Parameters")
        self.add_text_input("sparse", "sparse", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'contrasts', 'sparse']:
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
        chamada = "contr.sdif(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassCorrespBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'corresp'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "corresp"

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
        chamada = "corresp(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassCovMcdBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cov.mcd'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cov.mcd"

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
        chamada = "cov.mcd(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassCovMveBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cov.mve'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cov.mve"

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
        chamada = "cov.mve(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassCovRobBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cov.rob'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cov.rob"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("cor", "cor", tab="Parameters")
        self.add_text_input("quantile.used", "quantile.used", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("nsamp", "nsamp", tab="Parameters")
        self.add_text_input("seed", "seed", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'cor', 'quantile.used', 'method', 'nsamp', 'seed']:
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
        chamada = "cov.rob(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassCovTrobBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cov.trob'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cov.trob"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("wt", "wt", tab="Parameters")
        self.add_text_input("cor", "cor", tab="Parameters")
        self.add_text_input("center", "center", tab="Parameters")
        self.add_text_input("nu", "nu", tab="Parameters")
        self.add_text_input("maxit", "maxit", tab="Parameters")
        self.add_text_input("tol", "tol", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'wt', 'cor', 'center', 'nu', 'maxit', 'tol']:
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
        chamada = "cov.trob(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassDenumerateBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'denumerate'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "denumerate"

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
        chamada = "denumerate(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassDosePBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dose.p'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dose.p"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("obj", "obj", tab="Parameters")
        self.add_text_input("cf", "cf", tab="Parameters")
        self.add_text_input("p", "p", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['obj', 'cf', 'p']:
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
        chamada = "dose.p(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassDroptermBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dropterm'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dropterm"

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
        chamada = "dropterm(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassEnlistBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'enlist'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "enlist"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("vec", "vec", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['vec']:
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
        chamada = "enlist(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassEqscplotBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'eqscplot'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "eqscplot"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("ratio", "ratio", tab="Parameters")
        self.add_text_input("tol", "tol", tab="Parameters")
        self.add_text_input("uin", "uin", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'ratio', 'tol', 'uin']:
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
        chamada = "eqscplot(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class MassFbetaBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'fbeta'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "fbeta"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")
        self.add_text_input("beta", "beta", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'alpha', 'beta']:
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
        chamada = "fbeta(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassFitdistrBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'fitdistr'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "fitdistr"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("densfun", "densfun", tab="Parameters")
        self.add_text_input("start", "start", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'densfun', 'start']:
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
        chamada = "fitdistr(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassFractionsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'fractions'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "fractions"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("cycles", "cycles", tab="Parameters")
        self.add_text_input("max.denominator", "max.denominator", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'cycles', 'max.denominator']:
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
        chamada = "fractions(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassFrequencyPolygonBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'frequency.polygon'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "frequency.polygon"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("nclass", "nclass", tab="Parameters")
        self.add_text_input("xlab", "xlab", text='""', tab="Parameters")
        self.add_text_input("ylab", "ylab", text='""', tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'nclass', 'xlab', 'ylab']:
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
        chamada = "frequency.polygon(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassGammaDispersionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gamma.dispersion'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gamma.dispersion"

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
        chamada = "gamma.dispersion(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassGammaShapeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gamma.shape'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gamma.shape"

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
        chamada = "gamma.shape(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassGinvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'ginv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "ginv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("X", "X", tab="Parameters")
        self.add_text_input("tol", "tol", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['X', 'tol']:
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
        chamada = "ginv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassGlmConvertBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glm.convert'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "glm.convert"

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
        chamada = "glm.convert(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassGlmNbBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glm.nb'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "glm.nb"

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
        self.add_text_input("start", "start", tab="Parameters")
        self.add_text_input("etastart", "etastart", tab="Parameters")
        self.add_text_input("mustart", "mustart", tab="Parameters")
        self.add_text_input("control", "control", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("contrasts", "contrasts", tab="Parameters")
        self.add_text_input("init.theta", "init.theta", tab="Parameters")
        self.add_text_input("link", "link", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'weights', 'subset', 'na.action', 'start', 'etastart', 'mustart', 'control', 'method', 'model', 'x', 'y', 'contrasts', 'init.theta', 'link']:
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
        chamada = "glm.nb(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassGlmmpqlBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glmmPQL'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "glmmPQL"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("fixed", "fixed", tab="Parameters")
        self.add_text_input("random", "random", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("correlation", "correlation", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("control", "control", tab="Parameters")
        self.add_text_input("niter", "niter", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['fixed', 'random', 'family', 'data', 'correlation', 'weights', 'control', 'niter', 'verbose']:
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
        chamada = "glmmPQL(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassHistFdBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hist.FD'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "hist.FD"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("prob", "prob", tab="Parameters")
        self.add_text_input("xlab", "xlab", text='""', tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'prob', 'xlab']:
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
        chamada = "hist.FD(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class MassHistScottBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hist.scott'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "hist.scott"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("prob", "prob", tab="Parameters")
        self.add_text_input("xlab", "xlab", text='""', tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'prob', 'xlab']:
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
        chamada = "hist.scott(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class MassHuberBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'huber'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "huber"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("k", "k", tab="Parameters")
        self.add_text_input("tol", "tol", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'k', 'tol']:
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
        chamada = "huber(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassHubersBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hubers'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "hubers"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("k", "k", tab="Parameters")
        self.add_text_input("mu", "mu", tab="Parameters")
        self.add_text_input("s", "s", tab="Parameters")
        self.add_text_input("initmu", "initmu", tab="Parameters")
        self.add_text_input("tol", "tol", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'k', 'mu', 's', 'initmu', 'tol']:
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
        chamada = "hubers(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassIsFractionsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'is.fractions'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "is.fractions"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("f", "f", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['f']:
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
        chamada = "is.fractions(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassIsomdsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'isoMDS'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "isoMDS"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("d", "d", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("k", "k", tab="Parameters")
        self.add_text_input("maxit", "maxit", tab="Parameters")
        self.add_text_input("trace", "trace", tab="Parameters")
        self.add_text_input("tol", "tol", tab="Parameters")
        self.add_text_input("p", "p", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['d', 'y', 'k', 'maxit', 'trace', 'tol', 'p']:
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
        chamada = "isoMDS(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassKde2dBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'kde2d'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "kde2d"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("h", "h", tab="Parameters")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("lims", "lims", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'h', 'n', 'lims']:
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
        chamada = "kde2d(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassLdaBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'lda'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "lda"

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
        chamada = "lda(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassLdahistBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'ldahist'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "ldahist"
    ARG_PROPERTY_MAP = {'width': 'arg_width'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("g", "g", tab="Parameters")
        self.add_text_input("nbins", "nbins", tab="Parameters")
        self.add_text_input("h", "h", tab="Parameters")
        self.add_text_input("x0", "x0", tab="Parameters")
        self.add_text_input("breaks", "breaks", tab="Parameters")
        self.add_text_input("xlim", "xlim", tab="Parameters")
        self.add_text_input("ymax", "ymax", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("sep", "sep", tab="Parameters")
        self.add_text_input("col", "col", text='"blue"', tab="Parameters")
        self.add_text_input("xlab", "xlab", text='""', tab="Parameters")
        self.add_text_input("bty", "bty", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data', 'g', 'nbins', 'h', 'x0', 'breaks', 'xlim', 'ymax', 'width', 'type', 'sep', 'col', 'xlab', 'bty']:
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
        chamada = "ldahist(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class MassLmGlsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'lm.gls'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "lm.gls"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("W", "W", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("inverse", "inverse", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("contrasts", "contrasts", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'W', 'subset', 'na.action', 'inverse', 'method', 'model', 'x', 'y', 'contrasts']:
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
        chamada = "lm.gls(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassLmRidgeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'lm.ridge'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "lm.ridge"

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
        self.add_text_input("lambda", "lambda", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("contrasts", "contrasts", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'subset', 'na.action', 'lambda', 'model', 'x', 'y', 'contrasts']:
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
        chamada = "lm.ridge(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassLmsregBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'lmsreg'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "lmsreg"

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
        chamada = "lmsreg(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassLoglmBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'loglm'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "loglm"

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

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'subset', 'na.action']:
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
        chamada = "loglm(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassLoglm1Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'loglm1'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "loglm1"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data']:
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
        chamada = "loglm1(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassLogtransBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'logtrans'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "logtrans"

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
        chamada = "logtrans(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassLqsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'lqs'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "lqs"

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
        chamada = "lqs(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassLqsFormulaBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'lqs.formula'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "lqs.formula"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")
        self.add_text_input("x.ret", "x.ret", tab="Parameters")
        self.add_text_input("y.ret", "y.ret", tab="Parameters")
        self.add_text_input("contrasts", "contrasts", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'method', 'subset', 'na.action', 'model', 'x.ret', 'y.ret', 'contrasts']:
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
        chamada = "lqs.formula(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassLtsregBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'ltsreg'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "ltsreg"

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
        chamada = "ltsreg(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassMcaBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'mca'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "mca"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("df", "df", tab="Parameters")
        self.add_text_input("nf", "nf", tab="Parameters")
        self.add_text_input("abbrev", "abbrev", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['df', 'nf', 'abbrev']:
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
        chamada = "mca(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassMvrnormBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'mvrnorm'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "mvrnorm"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("mu", "mu", tab="Parameters")
        self.add_text_input("Sigma", "Sigma", tab="Parameters")
        self.add_text_input("tol", "tol", tab="Parameters")
        self.add_text_input("empirical", "empirical", tab="Parameters")
        self.add_text_input("EISPACK", "EISPACK", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'mu', 'Sigma', 'tol', 'empirical', 'EISPACK']:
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
        chamada = "mvrnorm(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassNclassFreqBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'nclass.freq'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "nclass.freq"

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
        chamada = "nclass.freq(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassNegBinBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'neg.bin'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "neg.bin"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("theta", "theta", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['theta']:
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
        chamada = "neg.bin(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassNegativeBinomialBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'negative.binomial'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "negative.binomial"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("theta", "theta", tab="Parameters")
        self.add_text_input("link", "link", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['theta', 'link']:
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
        chamada = "negative.binomial(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassNegexpSsivalBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'negexp.SSival'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "negexp.SSival"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("mCall", "mCall", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("LHS", "LHS", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['mCall', 'data', 'LHS']:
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
        chamada = "negexp.SSival(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassNullBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'Null'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "Null"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("M", "M", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['M']:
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
        chamada = "Null(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassParcoordBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'parcoord'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "parcoord"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("col", "col", text='"blue"', tab="Parameters")
        self.add_text_input("lty", "lty", text='1', tab="Parameters")
        self.add_text_input("var.label", "var.label", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'col', 'lty', 'var.label']:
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
        chamada = "parcoord(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassPolrBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'polr'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "polr"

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
        self.add_text_input("start", "start", tab="Parameters")
        self.add_text_input("subset", "subset", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")
        self.add_text_input("contrasts", "contrasts", tab="Parameters")
        self.add_text_input("Hess", "Hess", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['formula', 'data', 'weights', 'start', 'subset', 'na.action', 'contrasts', 'Hess', 'model', 'method']:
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
        chamada = "polr(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassPsiBisquareBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'psi.bisquare'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "psi.bisquare"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("u", "u", tab="Parameters")
        self.add_text_input("c", "c", tab="Parameters")
        self.add_text_input("deriv", "deriv", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['u', 'c', 'deriv']:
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
        chamada = "psi.bisquare(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassPsiHampelBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'psi.hampel'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "psi.hampel"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("u", "u", tab="Parameters")
        self.add_text_input("a", "a", tab="Parameters")
        self.add_text_input("b", "b", tab="Parameters")
        self.add_text_input("c", "c", tab="Parameters")
        self.add_text_input("deriv", "deriv", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['u', 'a', 'b', 'c', 'deriv']:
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
        chamada = "psi.hampel(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassPsiHuberBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'psi.huber'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "psi.huber"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("u", "u", tab="Parameters")
        self.add_text_input("k", "k", tab="Parameters")
        self.add_text_input("deriv", "deriv", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['u', 'k', 'deriv']:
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
        chamada = "psi.huber(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassQdaBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'qda'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "qda"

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
        chamada = "qda(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassRationalBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rational'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rational"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("cycles", "cycles", tab="Parameters")
        self.add_text_input("max.denominator", "max.denominator", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'cycles', 'max.denominator']:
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
        chamada = "rational(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassRenumerateBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'renumerate'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "renumerate"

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
        chamada = "renumerate(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassRlmBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rlm'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rlm"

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
        chamada = "rlm(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassRmsCurvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rms.curv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rms.curv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("obj", "obj", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['obj']:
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
        chamada = "rms.curv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassRnegbinBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rnegbin'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rnegbin"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("mu", "mu", tab="Parameters")
        self.add_text_input("theta", "theta", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'mu', 'theta']:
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
        chamada = "rnegbin(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassSammonBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'sammon'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "sammon"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("d", "d", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("k", "k", tab="Parameters")
        self.add_text_input("niter", "niter", tab="Parameters")
        self.add_text_input("trace", "trace", tab="Parameters")
        self.add_text_input("magic", "magic", tab="Parameters")
        self.add_text_input("tol", "tol", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['d', 'y', 'k', 'niter', 'trace', 'magic', 'tol']:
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
        chamada = "sammon(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassSelectBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'select'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "select"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("obj", "obj", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['obj']:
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
        chamada = "select(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassShepardBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'Shepard'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "Shepard"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("d", "d", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("p", "p", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['d', 'x', 'p']:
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
        chamada = "Shepard(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassStdresBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'stdres'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "stdres"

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
        chamada = "stdres(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassStepaicBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'stepAIC'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "stepAIC"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("scope", "scope", tab="Parameters")
        self.add_text_input("scale", "scale", tab="Parameters")
        self.add_text_input("direction", "direction", tab="Parameters")
        self.add_text_input("trace", "trace", tab="Parameters")
        self.add_text_input("keep", "keep", tab="Parameters")
        self.add_text_input("steps", "steps", tab="Parameters")
        self.add_text_input("use.start", "use.start", tab="Parameters")
        self.add_text_input("k", "k", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'scope', 'scale', 'direction', 'trace', 'keep', 'steps', 'use.start', 'k']:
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
        chamada = "stepAIC(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassStudresBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'studres'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "studres"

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
        chamada = "studres(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassThetaMdBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'theta.md'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "theta.md"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("mu", "mu", tab="Parameters")
        self.add_text_input("dfr", "dfr", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("limit", "limit", tab="Parameters")
        self.add_text_input("eps", "eps", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'mu', 'dfr', 'weights', 'limit', 'eps']:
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
        chamada = "theta.md(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassThetaMlBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'theta.ml'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "theta.ml"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("mu", "mu", tab="Parameters")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("limit", "limit", tab="Parameters")
        self.add_text_input("eps", "eps", tab="Parameters")
        self.add_text_input("trace", "trace", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'mu', 'n', 'weights', 'limit', 'eps', 'trace']:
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
        chamada = "theta.ml(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassThetaMmBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'theta.mm'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "theta.mm"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("mu", "mu", tab="Parameters")
        self.add_text_input("dfr", "dfr", tab="Parameters")
        self.add_text_input("weights", "weights", tab="Parameters")
        self.add_text_input("limit", "limit", tab="Parameters")
        self.add_text_input("eps", "eps", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'mu', 'dfr', 'weights', 'limit', 'eps']:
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
        chamada = "theta.mm(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassTruehistBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'truehist'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "truehist"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("nbins", "nbins", tab="Parameters")
        self.add_text_input("h", "h", tab="Parameters")
        self.add_text_input("x0", "x0", tab="Parameters")
        self.add_text_input("breaks", "breaks", tab="Parameters")
        self.add_text_input("prob", "prob", tab="Parameters")
        self.add_text_input("xlim", "xlim", tab="Parameters")
        self.add_text_input("ymax", "ymax", tab="Parameters")
        self.add_text_input("col", "col", text='"blue"', tab="Parameters")
        self.add_text_input("xlab", "xlab", text='""', tab="Parameters")
        self.add_text_input("bty", "bty", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data', 'nbins', 'h', 'x0', 'breaks', 'prob', 'xlim', 'ymax', 'col', 'xlab', 'bty']:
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
        chamada = "truehist(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class MassUcvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'ucv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "ucv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("nb", "nb", tab="Parameters")
        self.add_text_input("lower", "lower", tab="Parameters")
        self.add_text_input("upper", "upper", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'nb', 'lower', 'upper']:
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
        chamada = "ucv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassWidthSjBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'width.SJ'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "width.SJ"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("nb", "nb", tab="Parameters")
        self.add_text_input("lower", "lower", tab="Parameters")
        self.add_text_input("upper", "upper", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'nb', 'lower', 'upper', 'method']:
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
        chamada = "width.SJ(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class MassWriteMatrixBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'write.matrix'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "write.matrix"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("sep", "sep", tab="Parameters")
        self.add_text_input("blocksize", "blocksize", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'file', 'sep', 'blocksize']:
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
        chamada = "write.matrix(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"