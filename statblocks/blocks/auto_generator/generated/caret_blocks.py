"""
Autor: George Silva Alves
Data: 23/03/2026
Descricao: Blocos auto-gerados a partir de funcoes do pacote R 'caret'.

Este arquivo eh gerado automaticamente. Se voce precisar alterar o comportamento, edite o gerador em 'blocks/auto_generator/r_block_generator.py'.
"""

from __future__ import annotations

# Importa o BaseBlock do StatBlocks.
from statblocks.core.base_block import BaseBlock


class CaretAnovascoresBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'anovaScores'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "anovaScores"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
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
        for arg in ['x', 'y']:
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
        chamada = "anovaScores(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretAvnnetBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'avNNet'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "avNNet"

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
        chamada = "avNNet(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretBagBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bag'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "bag"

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
        chamada = "bag(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretBagcontrolBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bagControl'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "bagControl"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("fit", "fit", tab="Parameters")
        self.add_text_input("predict", "predict", tab="Parameters")
        self.add_text_input("aggregate", "aggregate", tab="Parameters")
        self.add_text_input("downSample", "downSample", tab="Parameters")
        self.add_text_input("oob", "oob", tab="Parameters")
        self.add_text_input("allowParallel", "allowParallel", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['fit', 'predict', 'aggregate', 'downSample', 'oob', 'allowParallel']:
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
        chamada = "bagControl(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretBagearthBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bagEarth'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "bagEarth"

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
        chamada = "bagEarth(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretBagearthstatsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bagEarthStats'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "bagEarthStats"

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
        chamada = "bagEarthStats(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretBagfdaBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bagFDA'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "bagFDA"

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
        chamada = "bagFDA(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretBestBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'best'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "best"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")
        self.add_text_input("maximize", "maximize", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'metric', 'maximize']:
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
        chamada = "best(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretBoxcoxtransBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'BoxCoxTrans'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "BoxCoxTrans"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("y", "y", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y']:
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
        chamada = "BoxCoxTrans(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class CaretCalibrationBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'calibration'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "calibration"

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
        chamada = "calibration(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretCaretthemeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'caretTheme'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "caretTheme"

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
        chamada = "caretTheme(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretCforeststatsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cforestStats'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cforestStats"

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
        chamada = "cforestStats(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretCheckconditionalxBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'checkConditionalX'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "checkConditionalX"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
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
        for arg in ['x', 'y']:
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
        chamada = "checkConditionalX(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretCheckinstallBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'checkInstall'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "checkInstall"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pkg", "pkg", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pkg']:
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
        chamada = "checkInstall(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretCheckresamplesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'checkResamples'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "checkResamples"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("index", "index", tab="Parameters")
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
        for arg in ['index', 'x', 'y']:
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
        chamada = "checkResamples(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretClass2indBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'class2ind'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "class2ind"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("drop2nd", "drop2nd", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'drop2nd']:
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
        chamada = "class2ind(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretClassdistBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'classDist'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "classDist"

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
        chamada = "classDist(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretClusterBlock(BaseBlock):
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

class CaretCompareModelsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'compare_models'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "compare_models"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("a", "a", tab="Parameters")
        self.add_text_input("b", "b", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['a', 'b', 'metric']:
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
        chamada = "compare_models(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretConfusionmatrixBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'confusionMatrix'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "confusionMatrix"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data']:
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
        chamada = "confusionMatrix(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretConfusionmatrixTrainBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'confusionMatrix.train'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "confusionMatrix.train"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("norm", "norm", tab="Parameters")
        self.add_text_input("dnn", "dnn", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data', 'norm', 'dnn']:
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
        chamada = "confusionMatrix.train(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretContrDummyBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'contr.dummy'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "contr.dummy"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n']:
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
        chamada = "contr.dummy(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretContrLtfrBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'contr.ltfr'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "contr.ltfr"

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
        chamada = "contr.ltfr(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretCreatedatapartitionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'createDataPartition'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "createDataPartition"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("times", "times", tab="Parameters")
        self.add_text_input("p", "p", tab="Parameters")
        self.add_text_input("list", "list", tab="Parameters")
        self.add_text_input("groups", "groups", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'times', 'p', 'list', 'groups']:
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
        chamada = "createDataPartition(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretCreatefoldsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'createFolds'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "createFolds"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("k", "k", tab="Parameters")
        self.add_text_input("list", "list", tab="Parameters")
        self.add_text_input("returnTrain", "returnTrain", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'k', 'list', 'returnTrain']:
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
        chamada = "createFolds(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretCreatemodelBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'createModel'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "createModel"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("wts", "wts", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("tuneValue", "tuneValue", tab="Parameters")
        self.add_text_input("obsLevels", "obsLevels", tab="Parameters")
        self.add_text_input("pp", "pp", tab="Parameters")
        self.add_text_input("last", "last", tab="Parameters")
        self.add_text_input("sampling", "sampling", tab="Parameters")
        self.add_text_input("classProbs", "classProbs", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'wts', 'method', 'tuneValue', 'obsLevels', 'pp', 'last', 'sampling', 'classProbs']:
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
        chamada = "createModel(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretCreatemultifoldsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'createMultiFolds'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "createMultiFolds"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("k", "k", tab="Parameters")
        self.add_text_input("times", "times", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'k', 'times']:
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
        chamada = "createMultiFolds(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretCreateresampleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'createResample'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "createResample"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("times", "times", tab="Parameters")
        self.add_text_input("list", "list", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'times', 'list']:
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
        chamada = "createResample(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretCreatetimeslicesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'createTimeSlices'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "createTimeSlices"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("initialWindow", "initialWindow", tab="Parameters")
        self.add_text_input("horizon", "horizon", tab="Parameters")
        self.add_text_input("fixedWindow", "fixedWindow", tab="Parameters")
        self.add_text_input("skip", "skip", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'initialWindow', 'horizon', 'fixedWindow', 'skip']:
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
        chamada = "createTimeSlices(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretDefaultsummaryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'defaultSummary'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "defaultSummary"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("lev", "lev", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data', 'lev', 'model']:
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
        chamada = "defaultSummary(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretDotplotBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dotPlot'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dotPlot"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("top", "top", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'top']:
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
        chamada = "dotPlot(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class CaretDownsampleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'downSample'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "downSample"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("list", "list", tab="Parameters")
        self.add_text_input("yname", "yname", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'list', 'yname']:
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
        chamada = "downSample(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretDummyvarsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dummyVars'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dummyVars"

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
        chamada = "dummyVars(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretExpandparametersBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'expandParameters'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "expandParameters"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("fixed", "fixed", tab="Parameters")
        self.add_text_input("seq", "seq", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['fixed', 'seq']:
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
        chamada = "expandParameters(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretExpotransBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'expoTrans'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "expoTrans"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y']:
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
        chamada = "expoTrans(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretExtractpredictionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'extractPrediction'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "extractPrediction"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("models", "models", tab="Parameters")
        self.add_text_input("testX", "testX", tab="Parameters")
        self.add_text_input("testY", "testY", tab="Parameters")
        self.add_text_input("unkX", "unkX", tab="Parameters")
        self.add_text_input("unkOnly", "unkOnly", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['models', 'testX', 'testY', 'unkX', 'unkOnly', 'verbose']:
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
        chamada = "extractPrediction(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretExtractprobBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'extractProb'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "extractProb"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("models", "models", tab="Parameters")
        self.add_text_input("testX", "testX", tab="Parameters")
        self.add_text_input("testY", "testY", tab="Parameters")
        self.add_text_input("unkX", "unkX", tab="Parameters")
        self.add_text_input("unkOnly", "unkOnly", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['models', 'testX', 'testY', 'unkX', 'unkOnly', 'verbose']:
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
        chamada = "extractProb(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretFMeasBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'F_meas'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "F_meas"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data']:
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
        chamada = "F_meas(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretFeatureplotBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'featurePlot'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "featurePlot"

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
        self.add_text_input("plot", "plot", tab="Parameters")
        self.add_text_input("labels", "labels", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'plot', 'labels']:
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
        chamada = "featurePlot(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class CaretFiltervarimpBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'filterVarImp'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "filterVarImp"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("nonpara", "nonpara", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'nonpara']:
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
        chamada = "filterVarImp(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretFindcorrelationBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'findCorrelation'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "findCorrelation"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("cutoff", "cutoff", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("names", "names", tab="Parameters")
        self.add_text_input("exact", "exact", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'cutoff', 'verbose', 'names', 'exact']:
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
        chamada = "findCorrelation(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretFindlinearcombosBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'findLinearCombos'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "findLinearCombos"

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
        chamada = "findLinearCombos(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretFlattableBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'flatTable'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "flatTable"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pred", "pred", tab="Parameters")
        self.add_text_input("obs", "obs", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pred', 'obs']:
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
        chamada = "flatTable(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGafsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gafs'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gafs"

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
        chamada = "gafs(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGafsDefaultBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gafs.default'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gafs.default"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("iters", "iters", tab="Parameters")
        self.add_text_input("popSize", "popSize", tab="Parameters")
        self.add_text_input("pcrossover", "pcrossover", tab="Parameters")
        self.add_text_input("pmutation", "pmutation", tab="Parameters")
        self.add_text_input("elite", "elite", tab="Parameters")
        self.add_text_input("suggestions", "suggestions", tab="Parameters")
        self.add_text_input("differences", "differences", tab="Parameters")
        self.add_text_input("gafsControl", "gafsControl", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'iters', 'popSize', 'pcrossover', 'pmutation', 'elite', 'suggestions', 'differences', 'gafsControl']:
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
        chamada = "gafs.default(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGafsInitialBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gafs_initial'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gafs_initial"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("vars", "vars", tab="Parameters")
        self.add_text_input("popSize", "popSize", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['vars', 'popSize']:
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
        chamada = "gafs_initial(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGafsLrselectionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gafs_lrSelection'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gafs_lrSelection"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("population", "population", tab="Parameters")
        self.add_text_input("fitness", "fitness", tab="Parameters")
        self.add_text_input("r", "r", tab="Parameters")
        self.add_text_input("q", "q", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['population', 'fitness', 'r', 'q']:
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
        chamada = "gafs_lrSelection(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGafsRamutationBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gafs_raMutation'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gafs_raMutation"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("population", "population", tab="Parameters")
        self.add_text_input("parent", "parent", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['population', 'parent']:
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
        chamada = "gafs_raMutation(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGafsRwselectionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gafs_rwSelection'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gafs_rwSelection"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("population", "population", tab="Parameters")
        self.add_text_input("fitness", "fitness", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['population', 'fitness']:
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
        chamada = "gafs_rwSelection(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGafsSpcrossoverBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gafs_spCrossover'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gafs_spCrossover"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("population", "population", tab="Parameters")
        self.add_text_input("fitness", "fitness", tab="Parameters")
        self.add_text_input("parents", "parents", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['population', 'fitness', 'parents']:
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
        chamada = "gafs_spCrossover(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGafsTourselectionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gafs_tourSelection'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gafs_tourSelection"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("population", "population", tab="Parameters")
        self.add_text_input("fitness", "fitness", tab="Parameters")
        self.add_text_input("k", "k", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['population', 'fitness', 'k']:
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
        chamada = "gafs_tourSelection(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGafsUcrossoverBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gafs_uCrossover'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gafs_uCrossover"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("population", "population", tab="Parameters")
        self.add_text_input("parents", "parents", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['population', 'parents']:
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
        chamada = "gafs_uCrossover(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGafscontrolBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gafsControl'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gafsControl"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("functions", "functions", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")
        self.add_text_input("maximize", "maximize", tab="Parameters")
        self.add_text_input("number", "number", tab="Parameters")
        self.add_text_input("repeats", "repeats", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("returnResamp", "returnResamp", tab="Parameters")
        self.add_text_input("p", "p", tab="Parameters")
        self.add_text_input("index", "index", tab="Parameters")
        self.add_text_input("indexOut", "indexOut", tab="Parameters")
        self.add_text_input("seeds", "seeds", tab="Parameters")
        self.add_text_input("holdout", "holdout", tab="Parameters")
        self.add_text_input("genParallel", "genParallel", tab="Parameters")
        self.add_text_input("allowParallel", "allowParallel", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['functions', 'method', 'metric', 'maximize', 'number', 'repeats', 'verbose', 'returnResamp', 'p', 'index', 'indexOut', 'seeds', 'holdout', 'genParallel', 'allowParallel']:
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
        chamada = "gafsControl(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGamformulaBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gamFormula'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gamFormula"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("smoother", "smoother", tab="Parameters")
        self.add_text_input("cut", "cut", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data', 'smoother', 'cut', 'y']:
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
        chamada = "gamFormula(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGamscoresBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gamScores'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gamScores"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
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
        for arg in ['x', 'y']:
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
        chamada = "gamScores(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGetmodelinfoBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getModelInfo'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "getModelInfo"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("model", "model", tab="Parameters")
        self.add_text_input("regex", "regex", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['model', 'regex']:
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
        chamada = "getModelInfo(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGetsamplinginfoBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getSamplingInfo'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "getSamplingInfo"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("regex", "regex", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['method', 'regex']:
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
        chamada = "getSamplingInfo(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGettrainperfBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getTrainPerf'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "getTrainPerf"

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
        chamada = "getTrainPerf(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretGgplotGafsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'ggplot.gafs'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "ggplot.gafs"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("mapping", "mapping", tab="Parameters")
        self.add_text_input("environment", "environment", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data', 'mapping', 'environment']:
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
        chamada = "ggplot.gafs(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class CaretGgplotSafsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'ggplot.safs'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "ggplot.safs"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("mapping", "mapping", tab="Parameters")
        self.add_text_input("environment", "environment", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data', 'mapping', 'environment']:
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
        chamada = "ggplot.safs(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class CaretGroupkfoldBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'groupKFold'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "groupKFold"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("group", "group", tab="Parameters")
        self.add_text_input("k", "k", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['group', 'k']:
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
        chamada = "groupKFold(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretHastermsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hasTerms'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "hasTerms"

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
        chamada = "hasTerms(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretIcrBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'icr'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "icr"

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
        chamada = "icr(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretIndex2vecBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'index2vec'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "index2vec"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("vars", "vars", tab="Parameters")
        self.add_text_input("sign", "sign", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'vars', 'sign']:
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
        chamada = "index2vec(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretIpredstatsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'ipredStats'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "ipredStats"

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
        chamada = "ipredStats(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretKnn3Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'knn3'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "knn3"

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
        chamada = "knn3(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretKnn3trainBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'knn3Train'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "knn3Train"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("train", "train", tab="Parameters")
        self.add_text_input("test", "test", tab="Parameters")
        self.add_text_input("cl", "cl", tab="Parameters")
        self.add_text_input("k", "k", tab="Parameters")
        self.add_text_input("l", "l", tab="Parameters")
        self.add_text_input("prob", "prob", tab="Parameters")
        self.add_text_input("use.all", "use.all", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['train', 'test', 'cl', 'k', 'l', 'prob', 'use.all']:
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
        chamada = "knn3Train(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretKnnregBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'knnreg'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "knnreg"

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
        chamada = "knnreg(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretKnnregtrainBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'knnregTrain'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "knnregTrain"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("train", "train", tab="Parameters")
        self.add_text_input("test", "test", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("k", "k", tab="Parameters")
        self.add_text_input("use.all", "use.all", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['train', 'test', 'y', 'k', 'use.all']:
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
        chamada = "knnregTrain(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretLearningCurveDatBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'learning_curve_dat'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "learning_curve_dat"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("dat", "dat", tab="Parameters")
        self.add_text_input("outcome", "outcome", tab="Parameters")
        self.add_text_input("proportion", "proportion", tab="Parameters")
        self.add_text_input("test_prop", "test_prop", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['dat', 'outcome', 'proportion', 'test_prop', 'verbose']:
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
        chamada = "learning_curve_dat(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretLiftBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'lift'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "lift"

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
        chamada = "lift(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretLph071Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'LPH07_1'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "LPH07_1"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("noiseVars", "noiseVars", tab="Parameters")
        self.add_text_input("corrVars", "corrVars", tab="Parameters")
        self.add_text_input("corrType", "corrType", tab="Parameters")
        self.add_text_input("corrValue", "corrValue", tab="Parameters")
        self.add_text_input("factors", "factors", tab="Parameters")
        self.add_text_input("class", "class", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'noiseVars', 'corrVars', 'corrType', 'corrValue', 'factors', 'class']:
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
        chamada = "LPH07_1(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretLph072Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'LPH07_2'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "LPH07_2"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("noiseVars", "noiseVars", tab="Parameters")
        self.add_text_input("corrVars", "corrVars", tab="Parameters")
        self.add_text_input("corrType", "corrType", tab="Parameters")
        self.add_text_input("corrValue", "corrValue", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'noiseVars', 'corrVars', 'corrType', 'corrValue']:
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
        chamada = "LPH07_2(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretMaeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'MAE'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "MAE"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pred", "pred", tab="Parameters")
        self.add_text_input("obs", "obs", tab="Parameters")
        self.add_text_input("na.rm", "na.rm", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pred', 'obs', 'na.rm']:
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
        chamada = "MAE(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretMaxdissimBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'maxDissim'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "maxDissim"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("a", "a", tab="Parameters")
        self.add_text_input("b", "b", tab="Parameters")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("obj", "obj", tab="Parameters")
        self.add_text_input("useNames", "useNames", tab="Parameters")
        self.add_text_input("randomFrac", "randomFrac", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['a', 'b', 'n', 'obj', 'useNames', 'randomFrac', 'verbose']:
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
        chamada = "maxDissim(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretMeansdBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'MeanSD'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "MeanSD"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("exclude", "exclude", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'exclude']:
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
        chamada = "MeanSD(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretMindissBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'minDiss'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "minDiss"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("u", "u", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['u']:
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
        chamada = "minDiss(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretMnloglossBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'mnLogLoss'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "mnLogLoss"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("lev", "lev", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data', 'lev', 'model']:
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
        chamada = "mnLogLoss(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretModelcorBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'modelCor'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "modelCor"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'metric']:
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
        chamada = "modelCor(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretModellookupBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'modelLookup'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "modelLookup"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("model", "model", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['model']:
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
        chamada = "modelLookup(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretMulticlasssummaryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'multiClassSummary'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "multiClassSummary"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("lev", "lev", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data', 'lev', 'model']:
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
        chamada = "multiClassSummary(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretNearzerovarBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'nearZeroVar'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "nearZeroVar"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("freqCut", "freqCut", tab="Parameters")
        self.add_text_input("uniqueCut", "uniqueCut", tab="Parameters")
        self.add_text_input("saveMetrics", "saveMetrics", tab="Parameters")
        self.add_text_input("names", "names", tab="Parameters")
        self.add_text_input("foreach", "foreach", tab="Parameters")
        self.add_text_input("allowParallel", "allowParallel", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'freqCut', 'uniqueCut', 'saveMetrics', 'names', 'foreach', 'allowParallel']:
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
        chamada = "nearZeroVar(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretNegpredvalueBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'negPredValue'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "negPredValue"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data']:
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
        chamada = "negPredValue(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretNullmodelBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'nullModel'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "nullModel"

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
        chamada = "nullModel(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretNzvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'nzv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "nzv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("freqCut", "freqCut", tab="Parameters")
        self.add_text_input("uniqueCut", "uniqueCut", tab="Parameters")
        self.add_text_input("saveMetrics", "saveMetrics", tab="Parameters")
        self.add_text_input("names", "names", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'freqCut', 'uniqueCut', 'saveMetrics', 'names']:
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
        chamada = "nzv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretOneseBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'oneSE'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "oneSE"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")
        self.add_text_input("num", "num", tab="Parameters")
        self.add_text_input("maximize", "maximize", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'metric', 'num', 'maximize']:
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
        chamada = "oneSE(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretOutcomeConversionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'outcome_conversion'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "outcome_conversion"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("lv", "lv", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'lv']:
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
        chamada = "outcome_conversion(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPanelCalibrationBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'panel.calibration'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "panel.calibration"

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
        chamada = "panel.calibration(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPanelLiftBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'panel.lift'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "panel.lift"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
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
        for arg in ['x', 'y']:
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
        chamada = "panel.lift(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPanelLift2Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'panel.lift2'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "panel.lift2"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("pct", "pct", tab="Parameters")
        self.add_text_input("values", "values", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'pct', 'values']:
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
        chamada = "panel.lift2(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPanelNeedleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'panel.needle'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "panel.needle"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("horizontal", "horizontal", tab="Parameters")
        self.add_text_input("pch", "pch", text='16', tab="Parameters")
        self.add_text_input("col", "col", text='"blue"', tab="Parameters")
        self.add_text_input("lty", "lty", text='1', tab="Parameters")
        self.add_text_input("lwd", "lwd", text='1', tab="Parameters")
        self.add_text_input("col.line", "col.line", tab="Parameters")
        self.add_text_input("levels.fos", "levels.fos", tab="Parameters")
        self.add_text_input("groups", "groups", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'horizontal', 'pch', 'col', 'lty', 'lwd', 'col.line', 'levels.fos', 'groups']:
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
        chamada = "panel.needle(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPcannetBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'pcaNNet'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "pcaNNet"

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
        chamada = "pcaNNet(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPicksizebestBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'pickSizeBest'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "pickSizeBest"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")
        self.add_text_input("maximize", "maximize", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'metric', 'maximize']:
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
        chamada = "pickSizeBest(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPicksizetoleranceBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'pickSizeTolerance'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "pickSizeTolerance"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")
        self.add_text_input("tol", "tol", tab="Parameters")
        self.add_text_input("maximize", "maximize", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'metric', 'tol', 'maximize']:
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
        chamada = "pickSizeTolerance(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPickvarsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'pickVars'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "pickVars"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("size", "size", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['y', 'size']:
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
        chamada = "pickVars(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPlotGafsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'plot.gafs'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "plot.gafs"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")
        self.add_text_input("estimate", "estimate", tab="Parameters")
        self.add_text_input("output", "output", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'metric', 'estimate', 'output']:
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
        chamada = "plot.gafs(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class CaretPlotRfeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'plot.rfe'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "plot.rfe"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'metric']:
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
        chamada = "plot.rfe(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class CaretPlotSafsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'plot.safs'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "plot.safs"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")
        self.add_text_input("estimate", "estimate", tab="Parameters")
        self.add_text_input("output", "output", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'metric', 'estimate', 'output']:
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
        chamada = "plot.safs(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class CaretPlotTrainBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'plot.train'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "plot.train"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("plotType", "plotType", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")
        self.add_text_input("digits", "digits", tab="Parameters")
        self.add_text_input("xTrans", "xTrans", tab="Parameters")
        self.add_text_input("nameInStrip", "nameInStrip", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'plotType', 'metric', 'digits', 'xTrans', 'nameInStrip']:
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
        chamada = "plot.train(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class CaretPlotclassprobsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'plotClassProbs'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "plotClassProbs"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("plotType", "plotType", tab="Parameters")
        self.add_text_input("useObjects", "useObjects", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'plotType', 'useObjects']:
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
        chamada = "plotClassProbs(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class CaretPlotobsvspredBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'plotObsVsPred'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "plotObsVsPred"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("equalRanges", "equalRanges", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'equalRanges']:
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
        chamada = "plotObsVsPred(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class CaretPlsdaBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'plsda'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "plsda"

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
        chamada = "plsda(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPospredvalueBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'posPredValue'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "posPredValue"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data']:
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
        chamada = "posPredValue(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPostresampleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'postResample'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "postResample"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pred", "pred", tab="Parameters")
        self.add_text_input("obs", "obs", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pred', 'obs']:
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
        chamada = "postResample(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPrecisionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'precision'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "precision"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data']:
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
        chamada = "precision(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPredictBagearthBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'predict.bagEarth'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "predict.bagEarth"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("newdata", "newdata", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'newdata', 'type']:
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
        chamada = "predict.bagEarth(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPredictGafsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'predict.gafs'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "predict.gafs"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("newdata", "newdata", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'newdata']:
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
        chamada = "predict.gafs(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPredictTrainBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'predict.train'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "predict.train"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("newdata", "newdata", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("na.action", "na.action", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'newdata', 'type', 'na.action']:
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
        chamada = "predict.train(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPredictionfunctionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'predictionFunction'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "predictionFunction"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("modelFit", "modelFit", tab="Parameters")
        self.add_text_input("newdata", "newdata", tab="Parameters")
        self.add_text_input("preProc", "preProc", tab="Parameters")
        self.add_text_input("param", "param", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['method', 'modelFit', 'newdata', 'preProc', 'param']:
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
        chamada = "predictionFunction(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPredictorsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'predictors'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "predictors"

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
        chamada = "predictors(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPreprocessBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'preProcess'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "preProcess"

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
        chamada = "preProcess(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPrintTrainBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'print.train'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "print.train"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("printCall", "printCall", tab="Parameters")
        self.add_text_input("details", "details", tab="Parameters")
        self.add_text_input("selectCol", "selectCol", tab="Parameters")
        self.add_text_input("showSD", "showSD", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'printCall', 'details', 'selectCol', 'showSD']:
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
        chamada = "print.train(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretProbfunctionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'probFunction'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "probFunction"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("modelFit", "modelFit", tab="Parameters")
        self.add_text_input("newdata", "newdata", tab="Parameters")
        self.add_text_input("preProc", "preProc", tab="Parameters")
        self.add_text_input("param", "param", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['method', 'modelFit', 'newdata', 'preProc', 'param']:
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
        chamada = "probFunction(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretProgressBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'progress'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "progress"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("names", "names", tab="Parameters")
        self.add_text_input("iter", "iter", tab="Parameters")
        self.add_text_input("start", "start", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'names', 'iter', 'start']:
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
        chamada = "progress(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretPrsummaryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'prSummary'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "prSummary"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("lev", "lev", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data', 'lev', 'model']:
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
        chamada = "prSummary(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretR2Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'R2'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "R2"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pred", "pred", tab="Parameters")
        self.add_text_input("obs", "obs", tab="Parameters")
        self.add_text_input("formula", "formula", tab="Parameters")
        self.add_text_input("na.rm", "na.rm", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pred', 'obs', 'formula', 'na.rm']:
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
        chamada = "R2(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretRecallBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'recall'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "recall"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data']:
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
        chamada = "recall(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretResamplehistBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'resampleHist'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "resampleHist"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'type']:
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
        chamada = "resampleHist(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class CaretResamplesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'resamples'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "resamples"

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
        chamada = "resamples(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretResamplesummaryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'resampleSummary'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "resampleSummary"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("obs", "obs", tab="Parameters")
        self.add_text_input("resampled", "resampled", tab="Parameters")
        self.add_text_input("index", "index", tab="Parameters")
        self.add_text_input("keepData", "keepData", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['obs', 'resampled', 'index', 'keepData']:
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
        chamada = "resampleSummary(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretResamplewrapperBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'resampleWrapper'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "resampleWrapper"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("ind", "ind", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'ind']:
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
        chamada = "resampleWrapper(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretRfeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rfe'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rfe"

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
        chamada = "rfe(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretRfecontrolBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rfeControl'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rfeControl"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("functions", "functions", tab="Parameters")
        self.add_text_input("rerank", "rerank", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("saveDetails", "saveDetails", tab="Parameters")
        self.add_text_input("number", "number", tab="Parameters")
        self.add_text_input("repeats", "repeats", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("returnResamp", "returnResamp", tab="Parameters")
        self.add_text_input("p", "p", tab="Parameters")
        self.add_text_input("index", "index", tab="Parameters")
        self.add_text_input("indexOut", "indexOut", tab="Parameters")
        self.add_text_input("timingSamps", "timingSamps", tab="Parameters")
        self.add_text_input("seeds", "seeds", tab="Parameters")
        self.add_text_input("allowParallel", "allowParallel", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['functions', 'rerank', 'method', 'saveDetails', 'number', 'repeats', 'verbose', 'returnResamp', 'p', 'index', 'indexOut', 'timingSamps', 'seeds', 'allowParallel']:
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
        chamada = "rfeControl(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretRfeiterBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rfeIter'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rfeIter"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("testX", "testX", tab="Parameters")
        self.add_text_input("testY", "testY", tab="Parameters")
        self.add_text_input("sizes", "sizes", tab="Parameters")
        self.add_text_input("rfeControl", "rfeControl", tab="Parameters")
        self.add_text_input("label", "label", tab="Parameters")
        self.add_text_input("seeds", "seeds", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'testX', 'testY', 'sizes', 'rfeControl', 'label', 'seeds']:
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
        chamada = "rfeIter(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretRfstatsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rfStats'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rfStats"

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
        chamada = "rfStats(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretRmseBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RMSE'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "RMSE"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pred", "pred", tab="Parameters")
        self.add_text_input("obs", "obs", tab="Parameters")
        self.add_text_input("na.rm", "na.rm", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pred', 'obs', 'na.rm']:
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
        chamada = "RMSE(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSafsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'safs'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "safs"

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
        chamada = "safs(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSafsInitialBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'safs_initial'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "safs_initial"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("vars", "vars", tab="Parameters")
        self.add_text_input("prob", "prob", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['vars', 'prob']:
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
        chamada = "safs_initial(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSafsPerturbBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'safs_perturb'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "safs_perturb"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("vars", "vars", tab="Parameters")
        self.add_text_input("number", "number", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'vars', 'number']:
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
        chamada = "safs_perturb(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSafsProbBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'safs_prob'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "safs_prob"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("old", "old", tab="Parameters")
        self.add_text_input("new", "new", tab="Parameters")
        self.add_text_input("iteration", "iteration", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['old', 'new', 'iteration']:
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
        chamada = "safs_prob(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSafscontrolBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'safsControl'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "safsControl"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("functions", "functions", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")
        self.add_text_input("maximize", "maximize", tab="Parameters")
        self.add_text_input("number", "number", tab="Parameters")
        self.add_text_input("repeats", "repeats", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("returnResamp", "returnResamp", tab="Parameters")
        self.add_text_input("p", "p", tab="Parameters")
        self.add_text_input("index", "index", tab="Parameters")
        self.add_text_input("indexOut", "indexOut", tab="Parameters")
        self.add_text_input("seeds", "seeds", tab="Parameters")
        self.add_text_input("holdout", "holdout", tab="Parameters")
        self.add_text_input("improve", "improve", tab="Parameters")
        self.add_text_input("allowParallel", "allowParallel", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['functions', 'method', 'metric', 'maximize', 'number', 'repeats', 'verbose', 'returnResamp', 'p', 'index', 'indexOut', 'seeds', 'holdout', 'improve', 'allowParallel']:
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
        chamada = "safsControl(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSbfBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'sbf'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "sbf"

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
        chamada = "sbf(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSbfcontrolBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'sbfControl'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "sbfControl"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("functions", "functions", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("saveDetails", "saveDetails", tab="Parameters")
        self.add_text_input("number", "number", tab="Parameters")
        self.add_text_input("repeats", "repeats", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("returnResamp", "returnResamp", tab="Parameters")
        self.add_text_input("p", "p", tab="Parameters")
        self.add_text_input("index", "index", tab="Parameters")
        self.add_text_input("indexOut", "indexOut", tab="Parameters")
        self.add_text_input("timingSamps", "timingSamps", tab="Parameters")
        self.add_text_input("seeds", "seeds", tab="Parameters")
        self.add_text_input("allowParallel", "allowParallel", tab="Parameters")
        self.add_text_input("multivariate", "multivariate", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['functions', 'method', 'saveDetails', 'number', 'repeats', 'verbose', 'returnResamp', 'p', 'index', 'indexOut', 'timingSamps', 'seeds', 'allowParallel', 'multivariate']:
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
        chamada = "sbfControl(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSbfiterBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'sbfIter'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "sbfIter"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("testX", "testX", tab="Parameters")
        self.add_text_input("testY", "testY", tab="Parameters")
        self.add_text_input("testPerf", "testPerf", tab="Parameters")
        self.add_text_input("sbfControl", "sbfControl", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'testX', 'testY', 'testPerf', 'sbfControl']:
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
        chamada = "sbfIter(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSensitivityBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'sensitivity'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "sensitivity"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data']:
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
        chamada = "sensitivity(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSlc141Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'SLC14_1'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "SLC14_1"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("noiseVars", "noiseVars", tab="Parameters")
        self.add_text_input("corrVars", "corrVars", tab="Parameters")
        self.add_text_input("corrType", "corrType", tab="Parameters")
        self.add_text_input("corrValue", "corrValue", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'noiseVars', 'corrVars', 'corrType', 'corrValue']:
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
        chamada = "SLC14_1(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSlc142Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'SLC14_2'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "SLC14_2"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("noiseVars", "noiseVars", tab="Parameters")
        self.add_text_input("corrVars", "corrVars", tab="Parameters")
        self.add_text_input("corrType", "corrType", tab="Parameters")
        self.add_text_input("corrValue", "corrValue", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'noiseVars', 'corrVars', 'corrType', 'corrValue']:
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
        chamada = "SLC14_2(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSortimpBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'sortImp'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "sortImp"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("top", "top", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'top']:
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
        chamada = "sortImp(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSpatialsignBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'spatialSign'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "spatialSign"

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
        chamada = "spatialSign(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSpecificityBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'specificity'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "specificity"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data']:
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
        chamada = "specificity(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSplsdaBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'splsda'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "splsda"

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
        chamada = "splsda(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSumdissBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'sumDiss'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "sumDiss"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("u", "u", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['u']:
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
        chamada = "sumDiss(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretSummaryBagearthBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'summary.bagEarth'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "summary.bagEarth"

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
        chamada = "summary.bagEarth(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretThresholderBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'thresholder'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "thresholder"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("threshold", "threshold", tab="Parameters")
        self.add_text_input("final", "final", tab="Parameters")
        self.add_text_input("statistics", "statistics", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'threshold', 'final', 'statistics']:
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
        chamada = "thresholder(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretToleranceBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'tolerance'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "tolerance"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("metric", "metric", tab="Parameters")
        self.add_text_input("tol", "tol", tab="Parameters")
        self.add_text_input("maximize", "maximize", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'metric', 'tol', 'maximize']:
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
        chamada = "tolerance(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretTrainBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'train'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "train"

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
        chamada = "train(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretTraincontrolBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'trainControl'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "trainControl"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("number", "number", tab="Parameters")
        self.add_text_input("repeats", "repeats", tab="Parameters")
        self.add_text_input("p", "p", tab="Parameters")
        self.add_text_input("search", "search", tab="Parameters")
        self.add_text_input("initialWindow", "initialWindow", tab="Parameters")
        self.add_text_input("horizon", "horizon", tab="Parameters")
        self.add_text_input("fixedWindow", "fixedWindow", tab="Parameters")
        self.add_text_input("skip", "skip", tab="Parameters")
        self.add_text_input("verboseIter", "verboseIter", tab="Parameters")
        self.add_text_input("returnData", "returnData", tab="Parameters")
        self.add_text_input("returnResamp", "returnResamp", tab="Parameters")
        self.add_text_input("savePredictions", "savePredictions", tab="Parameters")
        self.add_text_input("classProbs", "classProbs", tab="Parameters")
        self.add_text_input("summaryFunction", "summaryFunction", tab="Parameters")
        self.add_text_input("selectionFunction", "selectionFunction", tab="Parameters")
        self.add_text_input("preProcOptions", "preProcOptions", tab="Parameters")
        self.add_text_input("sampling", "sampling", tab="Parameters")
        self.add_text_input("index", "index", tab="Parameters")
        self.add_text_input("indexOut", "indexOut", tab="Parameters")
        self.add_text_input("indexFinal", "indexFinal", tab="Parameters")
        self.add_text_input("timingSamps", "timingSamps", tab="Parameters")
        self.add_text_input("predictionBounds", "predictionBounds", tab="Parameters")
        self.add_text_input("seeds", "seeds", tab="Parameters")
        self.add_text_input("adaptive", "adaptive", tab="Parameters")
        self.add_text_input("trim", "trim", tab="Parameters")
        self.add_text_input("allowParallel", "allowParallel", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['method', 'number', 'repeats', 'p', 'search', 'initialWindow', 'horizon', 'fixedWindow', 'skip', 'verboseIter', 'returnData', 'returnResamp', 'savePredictions', 'classProbs', 'summaryFunction', 'selectionFunction', 'preProcOptions', 'sampling', 'index', 'indexOut', 'indexFinal', 'timingSamps', 'predictionBounds', 'seeds', 'adaptive', 'trim', 'allowParallel']:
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
        chamada = "trainControl(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretTwoclasssimBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'twoClassSim'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "twoClassSim"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("intercept", "intercept", tab="Parameters")
        self.add_text_input("linearVars", "linearVars", tab="Parameters")
        self.add_text_input("noiseVars", "noiseVars", tab="Parameters")
        self.add_text_input("corrVars", "corrVars", tab="Parameters")
        self.add_text_input("corrType", "corrType", tab="Parameters")
        self.add_text_input("corrValue", "corrValue", tab="Parameters")
        self.add_text_input("mislabel", "mislabel", tab="Parameters")
        self.add_text_input("ordinal", "ordinal", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'intercept', 'linearVars', 'noiseVars', 'corrVars', 'corrType', 'corrValue', 'mislabel', 'ordinal']:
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
        chamada = "twoClassSim(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretTwoclasssummaryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'twoClassSummary'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "twoClassSummary"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("lev", "lev", tab="Parameters")
        self.add_text_input("model", "model", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data', 'lev', 'model']:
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
        chamada = "twoClassSummary(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretUpsampleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'upSample'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "upSample"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("list", "list", tab="Parameters")
        self.add_text_input("yname", "yname", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'list', 'yname']:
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
        chamada = "upSample(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretVarSeqBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'var_seq'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "var_seq"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("p", "p", tab="Parameters")
        self.add_text_input("classification", "classification", tab="Parameters")
        self.add_text_input("len", "len", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['p', 'classification', 'len']:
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
        chamada = "var_seq(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretVarimpBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'varImp'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "varImp"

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
        chamada = "varImp(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class CaretWellNumberedBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'well_numbered'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "well_numbered"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("prefix", "prefix", tab="Parameters")
        self.add_text_input("items", "items", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['prefix', 'items']:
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
        chamada = "well_numbered(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"