"""
Autor: George Silva Alves
Data: 23/03/2026
Descricao: Blocos auto-gerados a partir de funcoes do pacote R 'utils'.

Este arquivo eh gerado automaticamente. Se voce precisar alterar o comportamento, edite o gerador em 'blocks/auto_generator/r_block_generator.py'.
"""

from __future__ import annotations

# Importa o BaseBlock do StatBlocks.
from statblocks.core.base_block import BaseBlock


class UtilsAdistBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'adist'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "adist"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("costs", "costs", tab="Parameters")
        self.add_text_input("counts", "counts", tab="Parameters")
        self.add_text_input("fixed", "fixed", tab="Parameters")
        self.add_text_input("partial", "partial", tab="Parameters")
        self.add_text_input("ignore.case", "ignore.case", tab="Parameters")
        self.add_text_input("useBytes", "useBytes", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'costs', 'counts', 'fixed', 'partial', 'ignore.case', 'useBytes']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "adist(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAlarmBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'alarm'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "alarm"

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
        chamada = "alarm(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAproposBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'apropos'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "apropos"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("what", "what", tab="Parameters")
        self.add_text_input("where", "where", tab="Parameters")
        self.add_text_input("ignore.case", "ignore.case", tab="Parameters")
        self.add_text_input("dot_internals", "dot_internals", tab="Parameters")
        self.add_text_input("mode", "mode", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['what', 'where', 'ignore.case', 'dot_internals', 'mode']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "apropos(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAregexecBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'aregexec'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "aregexec"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pattern", "pattern", tab="Parameters")
        self.add_text_input("text", "text", tab="Parameters")
        self.add_text_input("max.distance", "max.distance", tab="Parameters")
        self.add_text_input("costs", "costs", tab="Parameters")
        self.add_text_input("ignore.case", "ignore.case", tab="Parameters")
        self.add_text_input("fixed", "fixed", tab="Parameters")
        self.add_text_input("useBytes", "useBytes", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pattern', 'text', 'max.distance', 'costs', 'ignore.case', 'fixed', 'useBytes']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "aregexec(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsArgsanywhereBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'argsAnywhere'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "argsAnywhere"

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
        chamada = "argsAnywhere(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsArrangewindowsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'arrangeWindows'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "arrangeWindows"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("action", "action", tab="Parameters")
        self.add_text_input("windows", "windows", tab="Parameters")
        self.add_text_input("preserve", "preserve", tab="Parameters")
        self.add_text_input("outer", "outer", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['action', 'windows', 'preserve', 'outer']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "arrangeWindows(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAsPersonBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'as.person'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "as.person"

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
        chamada = "as.person(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAsPersonlistBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'as.personList'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "as.personList"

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
        chamada = "as.personList(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAsRelistableBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'as.relistable'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "as.relistable"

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
        chamada = "as.relistable(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAsRomanBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'as.roman'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "as.roman"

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
        chamada = "as.roman(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAsdatebuiltBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'asDateBuilt'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "asDateBuilt"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("built", "built", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['built']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "asDateBuilt(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAskyesnoBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'askYesNo'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "askYesNo"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("msg", "msg", tab="Parameters")
        self.add_text_input("default", "default", tab="Parameters")
        self.add_text_input("prompts", "prompts", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['msg', 'default', 'prompts']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "askYesNo(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAspellBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'aspell'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "aspell"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("files", "files", tab="Parameters")
        self.add_text_input("filter", "filter", tab="Parameters")
        self.add_text_input("control", "control", tab="Parameters")
        self.add_text_input("encoding", "encoding", tab="Parameters")
        self.add_text_input("program", "program", tab="Parameters")
        self.add_text_input("dictionaries", "dictionaries", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['files', 'filter', 'control', 'encoding', 'program', 'dictionaries']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "aspell(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAspellPackageCFilesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'aspell_package_C_files'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "aspell_package_C_files"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("dir", "dir", tab="Parameters")
        self.add_text_input("ignore", "ignore", tab="Parameters")
        self.add_text_input("control", "control", tab="Parameters")
        self.add_text_input("program", "program", tab="Parameters")
        self.add_text_input("dictionaries", "dictionaries", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['dir', 'ignore', 'control', 'program', 'dictionaries']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "aspell_package_C_files(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAspellPackageRFilesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'aspell_package_R_files'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "aspell_package_R_files"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("dir", "dir", tab="Parameters")
        self.add_text_input("ignore", "ignore", tab="Parameters")
        self.add_text_input("control", "control", tab="Parameters")
        self.add_text_input("program", "program", tab="Parameters")
        self.add_text_input("dictionaries", "dictionaries", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['dir', 'ignore', 'control', 'program', 'dictionaries']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "aspell_package_R_files(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAspellPackageRdFilesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'aspell_package_Rd_files'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "aspell_package_Rd_files"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("dir", "dir", tab="Parameters")
        self.add_text_input("drop", "drop", tab="Parameters")
        self.add_text_input("control", "control", tab="Parameters")
        self.add_text_input("program", "program", tab="Parameters")
        self.add_text_input("dictionaries", "dictionaries", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['dir', 'drop', 'control', 'program', 'dictionaries']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "aspell_package_Rd_files(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAspellPackageVignettesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'aspell_package_vignettes'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "aspell_package_vignettes"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("dir", "dir", tab="Parameters")
        self.add_text_input("control", "control", tab="Parameters")
        self.add_text_input("program", "program", tab="Parameters")
        self.add_text_input("dictionaries", "dictionaries", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['dir', 'control', 'program', 'dictionaries']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "aspell_package_vignettes(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAspellWritePersonalDictionaryFileBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'aspell_write_personal_dictionary_file'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "aspell_write_personal_dictionary_file"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("out", "out", tab="Parameters")
        self.add_text_input("language", "language", tab="Parameters")
        self.add_text_input("program", "program", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'out', 'language', 'program']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "aspell_write_personal_dictionary_file(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAssigninmynamespaceBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'assignInMyNamespace'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "assignInMyNamespace"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("value", "value", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'value']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "assignInMyNamespace(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAssigninnamespaceBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'assignInNamespace'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "assignInNamespace"
    ARG_PROPERTY_MAP = {'pos': 'arg_pos'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("value", "value", tab="Parameters")
        self.add_text_input("ns", "ns", tab="Parameters")
        self.add_text_input("arg_pos", "pos", tab="Parameters")
        self.add_text_input("envir", "envir", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'value', 'ns', 'pos', 'envir']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "assignInNamespace(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsAvailablePackagesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'available.packages'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "available.packages"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("contriburl", "contriburl", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("fields", "fields", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("filters", "filters", tab="Parameters")
        self.add_text_input("repos", "repos", tab="Parameters")
        self.add_text_input("ignore_repo_cache", "ignore_repo_cache", tab="Parameters")
        self.add_text_input("max_repo_cache_age", "max_repo_cache_age", tab="Parameters")
        self.add_text_input("cache_user_dir", "cache_user_dir", tab="Parameters")
        self.add_text_input("quiet", "quiet", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['contriburl', 'method', 'fields', 'type', 'filters', 'repos', 'ignore_repo_cache', 'max_repo_cache_age', 'cache_user_dir', 'quiet', 'verbose']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "available.packages(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsBibentryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bibentry'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "bibentry"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("bibtype", "bibtype", tab="Parameters")
        self.add_text_input("textVersion", "textVersion", tab="Parameters")
        self.add_text_input("header", "header", tab="Parameters")
        self.add_text_input("footer", "footer", tab="Parameters")
        self.add_text_input("key", "key", tab="Parameters")
        self.add_text_input("other", "other", tab="Parameters")
        self.add_text_input("mheader", "mheader", tab="Parameters")
        self.add_text_input("mfooter", "mfooter", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['bibtype', 'textVersion', 'header', 'footer', 'key', 'other', 'mheader', 'mfooter']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "bibentry(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsBrowseenvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'browseEnv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "browseEnv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("envir", "envir", tab="Parameters")
        self.add_text_input("pattern", "pattern", tab="Parameters")
        self.add_text_input("excludepatt", "excludepatt", tab="Parameters")
        self.add_text_input("html", "html", tab="Parameters")
        self.add_text_input("expanded", "expanded", tab="Parameters")
        self.add_text_input("properties", "properties", tab="Parameters")
        self.add_text_input("main", "main", text='""', tab="Parameters")
        self.add_text_input("debugMe", "debugMe", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['envir', 'pattern', 'excludepatt', 'html', 'expanded', 'properties', 'main', 'debugMe']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "browseEnv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsBrowseurlBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'browseURL'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "browseURL"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("url", "url", tab="Parameters")
        self.add_text_input("browser", "browser", tab="Parameters")
        self.add_text_input("encodeIfNeeded", "encodeIfNeeded", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['url', 'browser', 'encodeIfNeeded']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "browseURL(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsBrowsevignettesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'browseVignettes'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "browseVignettes"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("all", "all", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['package', 'lib.loc', 'all']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "browseVignettes(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsBugReportBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bug.report'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "bug.report"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("subject", "subject", tab="Parameters")
        self.add_text_input("address", "address", tab="Parameters")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['subject', 'address', 'file', 'package', 'lib.loc']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "bug.report(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCaptureOutputBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'capture.output'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "capture.output"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("append", "append", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("split", "split", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'append', 'type', 'split']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "capture.output(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsChangedfilesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'changedFiles'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "changedFiles"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("before", "before", tab="Parameters")
        self.add_text_input("after", "after", tab="Parameters")
        self.add_text_input("path", "path", tab="Parameters")
        self.add_text_input("timestamp", "timestamp", tab="Parameters")
        self.add_text_input("check.file.info", "check.file.info", tab="Parameters")
        self.add_text_input("md5sum", "md5sum", tab="Parameters")
        self.add_text_input("digest", "digest", tab="Parameters")
        self.add_text_input("full.names", "full.names", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['before', 'after', 'path', 'timestamp', 'check.file.info', 'md5sum', 'digest', 'full.names']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "changedFiles(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCharclassBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'charClass'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "charClass"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("class", "class", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'class']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "charClass(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCheckcranBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'checkCRAN'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "checkCRAN"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("method", "method", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['method']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "checkCRAN(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsChooseDirBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'choose.dir'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "choose.dir"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("default", "default", tab="Parameters")
        self.add_text_input("caption", "caption", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['default', 'caption']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "choose.dir(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsChooseFilesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'choose.files'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "choose.files"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("default", "default", tab="Parameters")
        self.add_text_input("caption", "caption", tab="Parameters")
        self.add_text_input("multi", "multi", tab="Parameters")
        self.add_text_input("filters", "filters", tab="Parameters")
        self.add_text_input("index", "index", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['default', 'caption', 'multi', 'filters', 'index']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "choose.files(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsChoosebiocmirrorBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'chooseBioCmirror'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "chooseBioCmirror"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("graphics", "graphics", tab="Parameters")
        self.add_text_input("ind", "ind", tab="Parameters")
        self.add_text_input("local.only", "local.only", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['graphics', 'ind', 'local.only']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "chooseBioCmirror(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsChoosecranmirrorBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'chooseCRANmirror'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "chooseCRANmirror"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("graphics", "graphics", tab="Parameters")
        self.add_text_input("ind", "ind", tab="Parameters")
        self.add_text_input("local.only", "local.only", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['graphics', 'ind', 'local.only']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "chooseCRANmirror(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCitationBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'citation'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "citation"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("auto", "auto", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['package', 'lib.loc', 'auto']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "citation(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCiteBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cite'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "cite"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("keys", "keys", tab="Parameters")
        self.add_text_input("bib", "bib", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['keys', 'bib']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "cite(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCitenatbibBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'citeNatbib'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "citeNatbib"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("keys", "keys", tab="Parameters")
        self.add_text_input("bib", "bib", tab="Parameters")
        self.add_text_input("textual", "textual", tab="Parameters")
        self.add_text_input("before", "before", tab="Parameters")
        self.add_text_input("after", "after", tab="Parameters")
        self.add_text_input("mode", "mode", tab="Parameters")
        self.add_text_input("abbreviate", "abbreviate", tab="Parameters")
        self.add_text_input("longnamesfirst", "longnamesfirst", tab="Parameters")
        self.add_text_input("bibpunct", "bibpunct", tab="Parameters")
        self.add_text_input("previous", "previous", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['keys', 'bib', 'textual', 'before', 'after', 'mode', 'abbreviate', 'longnamesfirst', 'bibpunct', 'previous']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "citeNatbib(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCitentryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'citEntry'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "citEntry"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("entry", "entry", tab="Parameters")
        self.add_text_input("textVersion", "textVersion", tab="Parameters")
        self.add_text_input("header", "header", tab="Parameters")
        self.add_text_input("footer", "footer", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['entry', 'textVersion', 'header', 'footer']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "citEntry(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCitfooterBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'citFooter'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "citFooter"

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
        chamada = "citFooter(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCitheaderBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'citHeader'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "citHeader"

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
        chamada = "citHeader(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCloseSocketBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'close.socket'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "close.socket"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("socket", "socket", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['socket']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "close.socket(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsClrhashBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'clrhash'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "clrhash"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("h", "h", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['h']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "clrhash(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCombnBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'combn'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "combn"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("m", "m", tab="Parameters")
        self.add_text_input("FUN", "FUN", tab="Parameters")
        self.add_text_input("simplify", "simplify", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'm', 'FUN', 'simplify']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "combn(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCompareversionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'compareVersion'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "compareVersion"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("a", "a", tab="Parameters")
        self.add_text_input("b", "b", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['a', 'b']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "compareVersion(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsContribUrlBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'contrib.url'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "contrib.url"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("repos", "repos", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['repos', 'type']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "contrib.url(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCountFieldsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'count.fields'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "count.fields"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("sep", "sep", tab="Parameters")
        self.add_text_input("quote", "quote", tab="Parameters")
        self.add_text_input("skip", "skip", tab="Parameters")
        self.add_text_input("blank.lines.skip", "blank.lines.skip", tab="Parameters")
        self.add_text_input("comment.char", "comment.char", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'sep', 'quote', 'skip', 'blank.lines.skip', 'comment.char']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "count.fields(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsCreatePostBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'create.post'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "create.post"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("instructions", "instructions", tab="Parameters")
        self.add_text_input("description", "description", tab="Parameters")
        self.add_text_input("subject", "subject", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("address", "address", tab="Parameters")
        self.add_text_input("ccaddress", "ccaddress", tab="Parameters")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("info", "info", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['instructions', 'description', 'subject', 'method', 'address', 'ccaddress', 'filename', 'info']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "create.post(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDataBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'data'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "data"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("list", "list", tab="Parameters")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("envir", "envir", tab="Parameters")
        self.add_text_input("overwrite", "overwrite", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['list', 'package', 'lib.loc', 'verbose', 'envir', 'overwrite']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "data(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDataEntryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'data.entry'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "data.entry"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("Modes", "Modes", tab="Parameters")
        self.add_text_input("Names", "Names", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['Modes', 'Names']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "data.entry(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDataentryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dataentry'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "dataentry"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("modes", "modes", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['data', 'modes']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dataentry(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'de'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "de"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("Modes", "Modes", tab="Parameters")
        self.add_text_input("Names", "Names", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['Modes', 'Names']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "de(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDeNcolsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'de.ncols'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "de.ncols"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("inlist", "inlist", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['inlist']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "de.ncols(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDeRestoreBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'de.restore'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "de.restore"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("inlist", "inlist", tab="Parameters")
        self.add_text_input("ncols", "ncols", tab="Parameters")
        self.add_text_input("coltypes", "coltypes", tab="Parameters")
        self.add_text_input("argnames", "argnames", tab="Parameters")
        self.add_text_input("args", "args", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['inlist', 'ncols', 'coltypes', 'argnames', 'args']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "de.restore(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDeSetupBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'de.setup'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "de.setup"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("ilist", "ilist", tab="Parameters")
        self.add_text_input("list.names", "list.names", tab="Parameters")
        self.add_text_input("incols", "incols", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['ilist', 'list.names', 'incols']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "de.setup(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDebugcallBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'debugcall'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "debugcall"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("call", "call", tab="Parameters")
        self.add_text_input("once", "once", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['call', 'once']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "debugcall(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDebuggerBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'debugger'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "debugger"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("dump", "dump", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['dump']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "debugger(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class UtilsDemoBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'demo'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "demo"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("topic", "topic", tab="Parameters")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("character.only", "character.only", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("echo", "echo", tab="Parameters")
        self.add_text_input("ask", "ask", tab="Parameters")
        self.add_text_input("encoding", "encoding", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['topic', 'package', 'lib.loc', 'character.only', 'verbose', 'type', 'echo', 'ask', 'encoding']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "demo(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDllVersionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'DLL.version'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "DLL.version"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("path", "path", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['path']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "DLL.version(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDownloadFileBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'download.file'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "download.file"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("url", "url", tab="Parameters")
        self.add_text_input("destfile", "destfile", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("quiet", "quiet", tab="Parameters")
        self.add_text_input("mode", "mode", tab="Parameters")
        self.add_text_input("cacheOK", "cacheOK", tab="Parameters")
        self.add_text_input("extra", "extra", tab="Parameters")
        self.add_text_input("headers", "headers", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['url', 'destfile', 'method', 'quiet', 'mode', 'cacheOK', 'extra', 'headers']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "download.file(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDownloadPackagesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'download.packages'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "download.packages"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("pkgs", "pkgs", tab="Parameters")
        self.add_text_input("destdir", "destdir", tab="Parameters")
        self.add_text_input("available", "available", tab="Parameters")
        self.add_text_input("repos", "repos", tab="Parameters")
        self.add_text_input("contriburl", "contriburl", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pkgs', 'destdir', 'available', 'repos', 'contriburl', 'method', 'type']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "download.packages(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsDumpFramesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dump.frames'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "dump.frames"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("dumpto", "dumpto", tab="Parameters")
        self.add_text_input("to.file", "to.file", tab="Parameters")
        self.add_text_input("include.GlobalEnv", "include.GlobalEnv", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['dumpto', 'to.file', 'include.GlobalEnv']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dump.frames(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsEditBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'edit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "edit"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_name", "name", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['name']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "edit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsEmacsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'emacs'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "emacs"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_name", "name", tab="Parameters")
        self.add_text_input("file", "file", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['name', 'file']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "emacs(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsExampleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'example'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "example"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("topic", "topic", tab="Parameters")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("character.only", "character.only", tab="Parameters")
        self.add_text_input("give.lines", "give.lines", tab="Parameters")
        self.add_text_input("local", "local", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("echo", "echo", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("setRNG", "setRNG", tab="Parameters")
        self.add_text_input("ask", "ask", tab="Parameters")
        self.add_text_input("prompt.prefix", "prompt.prefix", tab="Parameters")
        self.add_text_input("catch.aborts", "catch.aborts", tab="Parameters")
        self.add_text_input("run.dontrun", "run.dontrun", tab="Parameters")
        self.add_text_input("run.donttest", "run.donttest", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['topic', 'package', 'lib.loc', 'character.only', 'give.lines', 'local', 'type', 'echo', 'verbose', 'setRNG', 'ask', 'prompt.prefix', 'catch.aborts', 'run.dontrun', 'run.donttest']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "example(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsFileEditBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'file.edit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "file.edit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("title", "title", tab="Parameters")
        self.add_text_input("editor", "editor", tab="Parameters")
        self.add_text_input("fileEncoding", "fileEncoding", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['title', 'editor', 'fileEncoding']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "file.edit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsFileTestBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'file_test'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "file_test"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("op", "op", tab="Parameters")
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
        for arg in ['op', 'x', 'y']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "file_test(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsFilesnapshotBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'fileSnapshot'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "fileSnapshot"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("path", "path", tab="Parameters")
        self.add_text_input("file.info", "file.info", tab="Parameters")
        self.add_text_input("timestamp", "timestamp", tab="Parameters")
        self.add_text_input("md5sum", "md5sum", tab="Parameters")
        self.add_text_input("digest", "digest", tab="Parameters")
        self.add_text_input("full.names", "full.names", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['path', 'file.info', 'timestamp', 'md5sum', 'digest', 'full.names']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "fileSnapshot(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsFindBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'find'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "find"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("what", "what", tab="Parameters")
        self.add_text_input("mode", "mode", tab="Parameters")
        self.add_text_input("numeric", "numeric", tab="Parameters")
        self.add_text_input("simple.words", "simple.words", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['what', 'mode', 'numeric', 'simple.words']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "find(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsFindcranmirrorBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'findCRANmirror'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "findCRANmirror"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("type", "type", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['type']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "findCRANmirror(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsFindlinenumBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'findLineNum'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "findLineNum"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("srcfile", "srcfile", tab="Parameters")
        self.add_text_input("line", "line", tab="Parameters")
        self.add_text_input("nameonly", "nameonly", tab="Parameters")
        self.add_text_input("envir", "envir", tab="Parameters")
        self.add_text_input("lastenv", "lastenv", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['srcfile', 'line', 'nameonly', 'envir', 'lastenv']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "findLineNum(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsFindmatchesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'findMatches'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "findMatches"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pattern", "pattern", tab="Parameters")
        self.add_text_input("values", "values", tab="Parameters")
        self.add_text_input("fuzzy", "fuzzy", tab="Parameters")
        self.add_text_input("backtick", "backtick", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pattern', 'values', 'fuzzy', 'backtick']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "findMatches(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsFixBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'fix'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "fix"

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
        chamada = "fix(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsFixinnamespaceBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'fixInNamespace'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "fixInNamespace"
    ARG_PROPERTY_MAP = {'pos': 'arg_pos'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("ns", "ns", tab="Parameters")
        self.add_text_input("arg_pos", "pos", tab="Parameters")
        self.add_text_input("envir", "envir", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'ns', 'pos', 'envir']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "fixInNamespace(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsFlushConsoleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'flush.console'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "flush.console"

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
        chamada = "flush.console(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsFormatolBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'formatOL'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "formatOL"
    ARG_PROPERTY_MAP = {'width': 'arg_width'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("offset", "offset", tab="Parameters")
        self.add_text_input("start", "start", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'type', 'offset', 'start', 'width']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "formatOL(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsFormatulBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'formatUL'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "formatUL"
    ARG_PROPERTY_MAP = {'width': 'arg_width'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("label", "label", tab="Parameters")
        self.add_text_input("offset", "offset", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'label', 'offset', 'width']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "formatUL(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetanywhereBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getAnywhere'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getAnywhere"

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
        chamada = "getAnywhere(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetclipboardformatsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getClipboardFormats'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getClipboardFormats"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("numeric", "numeric", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['numeric']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getClipboardFormats(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetcranmirrorsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getCRANmirrors'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getCRANmirrors"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("all", "all", tab="Parameters")
        self.add_text_input("local.only", "local.only", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['all', 'local.only']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getCRANmirrors(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetfromnamespaceBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getFromNamespace'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getFromNamespace"
    ARG_PROPERTY_MAP = {'pos': 'arg_pos'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("ns", "ns", tab="Parameters")
        self.add_text_input("arg_pos", "pos", tab="Parameters")
        self.add_text_input("envir", "envir", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'ns', 'pos', 'envir']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getFromNamespace(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGethashBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gethash'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "gethash"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("h", "h", tab="Parameters")
        self.add_text_input("key", "key", tab="Parameters")
        self.add_text_input("nomatch", "nomatch", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['h', 'key', 'nomatch']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "gethash(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetidentificationBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getIdentification'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getIdentification"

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
        chamada = "getIdentification(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetparsedataBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getParseData'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getParseData"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("includeText", "includeText", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'includeText']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getParseData(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetparsetextBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getParseText'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getParseText"
    ARG_PROPERTY_MAP = {'id': 'arg_id'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("parseData", "parseData", tab="Parameters")
        self.add_text_input("arg_id", "id", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['parseData', 'id']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getParseText(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGets3methodBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getS3method'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getS3method"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("f", "f", tab="Parameters")
        self.add_text_input("class", "class", tab="Parameters")
        self.add_text_input("optional", "optional", tab="Parameters")
        self.add_text_input("envir", "envir", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['f', 'class', 'optional', 'envir']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getS3method(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetsrcdirectoryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getSrcDirectory'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getSrcDirectory"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("unique", "unique", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'unique']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getSrcDirectory(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetsrcfilenameBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getSrcFilename'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getSrcFilename"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("full.names", "full.names", tab="Parameters")
        self.add_text_input("unique", "unique", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'full.names', 'unique']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getSrcFilename(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetsrclocationBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getSrcLocation'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getSrcLocation"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("which", "which", tab="Parameters")
        self.add_text_input("first", "first", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'which', 'first']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getSrcLocation(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetsrcrefBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getSrcref'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getSrcref"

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
        chamada = "getSrcref(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGettxtprogressbarBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getTxtProgressBar'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getTxtProgressBar"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("pb", "pb", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pb']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getTxtProgressBar(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class UtilsGetwindowshandleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getWindowsHandle'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getWindowsHandle"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("which", "which", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['which']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getWindowsHandle(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetwindowshandlesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getWindowsHandles'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getWindowsHandles"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("which", "which", tab="Parameters")
        self.add_text_input("pattern", "pattern", tab="Parameters")
        self.add_text_input("minimized", "minimized", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['which', 'pattern', 'minimized']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getWindowsHandles(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetwindowtitleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getWindowTitle'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getWindowTitle"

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
        chamada = "getWindowTitle(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGetwinprogressbarBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getWinProgressBar'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "getWinProgressBar"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("pb", "pb", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pb']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getWinProgressBar(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class UtilsGlob2rxBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glob2rx'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "glob2rx"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pattern", "pattern", tab="Parameters")
        self.add_text_input("trim.head", "trim.head", tab="Parameters")
        self.add_text_input("trim.tail", "trim.tail", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pattern', 'trim.head', 'trim.tail']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "glob2rx(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsGlobalvariablesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'globalVariables'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "globalVariables"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("names", "names", tab="Parameters")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("add", "add", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['names', 'package', 'add']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "globalVariables(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsHashtabBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hashtab'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "hashtab"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("size", "size", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['type', 'size']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "hashtab(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsHasnameBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hasName'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "hasName"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("arg_name", "name", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'name']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "hasName(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsHeadBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'head'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "head"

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
        chamada = "head(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsHeadMatrixBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'head.matrix'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "head.matrix"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("n", "n", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'n']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "head.matrix(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsHelpBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'help'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "help"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("topic", "topic", tab="Parameters")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("try.all.packages", "try.all.packages", tab="Parameters")
        self.add_text_input("help_type", "help_type", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['topic', 'package', 'lib.loc', 'verbose', 'try.all.packages', 'help_type']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "help(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsHelpRequestBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'help.request'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "help.request"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("subject", "subject", tab="Parameters")
        self.add_text_input("address", "address", tab="Parameters")
        self.add_text_input("file", "file", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['subject', 'address', 'file']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "help.request(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsHelpSearchBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'help.search'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "help.search"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pattern", "pattern", tab="Parameters")
        self.add_text_input("fields", "fields", tab="Parameters")
        self.add_text_input("apropos", "apropos", tab="Parameters")
        self.add_text_input("keyword", "keyword", tab="Parameters")
        self.add_text_input("whatis", "whatis", tab="Parameters")
        self.add_text_input("ignore.case", "ignore.case", tab="Parameters")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("help.db", "help.db", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("rebuild", "rebuild", tab="Parameters")
        self.add_text_input("agrep", "agrep", tab="Parameters")
        self.add_text_input("use_UTF8", "use_UTF8", tab="Parameters")
        self.add_text_input("types", "types", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pattern', 'fields', 'apropos', 'keyword', 'whatis', 'ignore.case', 'package', 'lib.loc', 'help.db', 'verbose', 'rebuild', 'agrep', 'use_UTF8', 'types']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "help.search(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsHelpStartBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'help.start'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "help.start"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("update", "update", tab="Parameters")
        self.add_text_input("gui", "gui", tab="Parameters")
        self.add_text_input("browser", "browser", tab="Parameters")
        self.add_text_input("remote", "remote", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['update', 'gui', 'browser', 'remote']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "help.start(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsHistoryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'history'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "history"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("max.show", "max.show", tab="Parameters")
        self.add_text_input("reverse", "reverse", tab="Parameters")
        self.add_text_input("pattern", "pattern", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['max.show', 'reverse', 'pattern']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "history(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class UtilsHsearchDbBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hsearch_db'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "hsearch_db"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("types", "types", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("rebuild", "rebuild", tab="Parameters")
        self.add_text_input("use_UTF8", "use_UTF8", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['package', 'lib.loc', 'types', 'verbose', 'rebuild', 'use_UTF8']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "hsearch_db(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsHsearchDbConceptsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hsearch_db_concepts'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "hsearch_db_concepts"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("db", "db", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['db']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "hsearch_db_concepts(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsHsearchDbKeywordsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hsearch_db_keywords'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "hsearch_db_keywords"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("db", "db", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['db']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "hsearch_db_keywords(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsInstallPackagesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'install.packages'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "install.packages"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pkgs", "pkgs", tab="Parameters")
        self.add_text_input("lib", "lib", tab="Parameters")
        self.add_text_input("repos", "repos", tab="Parameters")
        self.add_text_input("contriburl", "contriburl", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("available", "available", tab="Parameters")
        self.add_text_input("destdir", "destdir", tab="Parameters")
        self.add_text_input("dependencies", "dependencies", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("configure.args", "configure.args", tab="Parameters")
        self.add_text_input("configure.vars", "configure.vars", tab="Parameters")
        self.add_text_input("clean", "clean", tab="Parameters")
        self.add_text_input("Ncpus", "Ncpus", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("libs_only", "libs_only", tab="Parameters")
        self.add_text_input("INSTALL_opts", "INSTALL_opts", tab="Parameters")
        self.add_text_input("quiet", "quiet", tab="Parameters")
        self.add_text_input("keep_outputs", "keep_outputs", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pkgs', 'lib', 'repos', 'contriburl', 'method', 'available', 'destdir', 'dependencies', 'type', 'configure.args', 'configure.vars', 'clean', 'Ncpus', 'verbose', 'libs_only', 'INSTALL_opts', 'quiet', 'keep_outputs']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "install.packages(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsInstalledPackagesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'installed.packages'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "installed.packages"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("priority", "priority", tab="Parameters")
        self.add_text_input("noCache", "noCache", tab="Parameters")
        self.add_text_input("cache_user_dir", "cache_user_dir", tab="Parameters")
        self.add_text_input("fields", "fields", tab="Parameters")
        self.add_text_input("subarch", "subarch", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['lib.loc', 'priority', 'noCache', 'cache_user_dir', 'fields', 'subarch']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "installed.packages(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsIsHashtabBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'is.hashtab'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "is.hashtab"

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
        chamada = "is.hashtab(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsIsRelistableBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'is.relistable'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "is.relistable"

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
        chamada = "is.relistable(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsIss3methodBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'isS3method'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "isS3method"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("f", "f", tab="Parameters")
        self.add_text_input("class", "class", tab="Parameters")
        self.add_text_input("envir", "envir", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['method', 'f', 'class', 'envir']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "isS3method(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsIss3stdgenericBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'isS3stdGeneric'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "isS3stdGeneric"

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
        chamada = "isS3stdGeneric(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsLimitedlabelsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'limitedLabels'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "limitedLabels"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("value", "value", tab="Parameters")
        self.add_text_input("maxwidth", "maxwidth", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['value', 'maxwidth']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "limitedLabels(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsLoadhistoryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'loadhistory'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "loadhistory"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("file", "file", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "loadhistory(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class UtilsLoadrconsoleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'loadRconsole'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "loadRconsole"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("file", "file", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "loadRconsole(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsLocaletocharsetBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'localeToCharset'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "localeToCharset"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("locale", "locale", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['locale']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "localeToCharset(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsLsStrBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'ls.str'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "ls.str"
    ARG_PROPERTY_MAP = {'pos': 'arg_pos', 'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_pos", "pos", tab="Parameters")
        self.add_text_input("arg_name", "name", tab="Parameters")
        self.add_text_input("envir", "envir", tab="Parameters")
        self.add_text_input("all.names", "all.names", tab="Parameters")
        self.add_text_input("pattern", "pattern", tab="Parameters")
        self.add_text_input("mode", "mode", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pos', 'name', 'envir', 'all.names', 'pattern', 'mode']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "ls.str(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsLsfStrBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'lsf.str'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "lsf.str"
    ARG_PROPERTY_MAP = {'pos': 'arg_pos'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_pos", "pos", tab="Parameters")
        self.add_text_input("envir", "envir", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pos', 'envir']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "lsf.str(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsMaintainerBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'maintainer'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "maintainer"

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
        chamada = "maintainer(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsMakePackagesHtmlBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'make.packages.html'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "make.packages.html"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("temp", "temp", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("docdir", "docdir", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['lib.loc', 'temp', 'verbose', 'docdir']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "make.packages.html(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsMakeSocketBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'make.socket'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "make.socket"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("host", "host", tab="Parameters")
        self.add_text_input("port", "port", tab="Parameters")
        self.add_text_input("fail", "fail", tab="Parameters")
        self.add_text_input("server", "server", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['host', 'port', 'fail', 'server']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "make.socket(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsMakerweavelatexcoderunnerBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'makeRweaveLatexCodeRunner'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "makeRweaveLatexCodeRunner"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("evalFunc", "evalFunc", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['evalFunc']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "makeRweaveLatexCodeRunner(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsMaphashBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'maphash'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "maphash"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("h", "h", tab="Parameters")
        self.add_text_input("FUN", "FUN", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['h', 'FUN']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "maphash(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsMemoryLimitBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'memory.limit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "memory.limit"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("size", "size", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['size']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "memory.limit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsMemorySizeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'memory.size'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "memory.size"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("max", "max", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['max']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "memory.size(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsMenuBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'menu'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "menu"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("choices", "choices", tab="Parameters")
        self.add_text_input("graphics", "graphics", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['choices', 'graphics', 'title']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "menu(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsMethodsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'methods'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "methods"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("generic.function", "generic.function", tab="Parameters")
        self.add_text_input("class", "class", tab="Parameters")
        self.add_text_input("all.names", "all.names", tab="Parameters")
        self.add_text_input("dropPath", "dropPath", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['generic.function', 'class', 'all.names', 'dropPath']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "methods(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsMirror2htmlBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'mirror2html'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "mirror2html"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("mirrors", "mirrors", tab="Parameters")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("head", "head", tab="Parameters")
        self.add_text_input("foot", "foot", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['mirrors', 'file', 'head', 'foot']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "mirror2html(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsModifylistBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'modifyList'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "modifyList"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("val", "val", tab="Parameters")
        self.add_text_input("keep.null", "keep.null", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'val', 'keep.null']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "modifyList(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsNewPackagesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'new.packages'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "new.packages"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("repos", "repos", tab="Parameters")
        self.add_text_input("contriburl", "contriburl", tab="Parameters")
        self.add_text_input("instPkgs", "instPkgs", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("available", "available", tab="Parameters")
        self.add_text_input("ask", "ask", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['lib.loc', 'repos', 'contriburl', 'instPkgs', 'method', 'available', 'ask', 'type']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "new.packages(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsNewsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'news'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "news"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("query", "query", tab="Parameters")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("format", "format", tab="Parameters")
        self.add_text_input("reader", "reader", tab="Parameters")
        self.add_text_input("db", "db", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['query', 'package', 'lib.loc', 'format', 'reader', 'db']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "news(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsNumhashBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'numhash'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "numhash"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("h", "h", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['h']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "numhash(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsObjectSizeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'object.size'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "object.size"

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
        chamada = "object.size(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsOldPackagesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'old.packages'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "old.packages"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("repos", "repos", tab="Parameters")
        self.add_text_input("contriburl", "contriburl", tab="Parameters")
        self.add_text_input("instPkgs", "instPkgs", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("available", "available", tab="Parameters")
        self.add_text_input("checkBuilt", "checkBuilt", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['lib.loc', 'repos', 'contriburl', 'instPkgs', 'method', 'available', 'checkBuilt', 'type']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "old.packages(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPackageSkeletonBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'package.skeleton'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "package.skeleton"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_name", "name", tab="Parameters")
        self.add_text_input("list", "list", tab="Parameters")
        self.add_text_input("environment", "environment", tab="Parameters")
        self.add_text_input("path", "path", tab="Parameters")
        self.add_text_input("force", "force", tab="Parameters")
        self.add_text_input("code_files", "code_files", tab="Parameters")
        self.add_text_input("encoding", "encoding", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['name', 'list', 'environment', 'path', 'force', 'code_files', 'encoding']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "package.skeleton(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPackagedateBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'packageDate'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "packageDate"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pkg", "pkg", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("date.fields", "date.fields", tab="Parameters")
        self.add_text_input("tryFormats", "tryFormats", tab="Parameters")
        self.add_text_input("desc", "desc", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pkg', 'lib.loc', 'date.fields', 'tryFormats', 'desc']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "packageDate(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPackagedescriptionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'packageDescription'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "packageDescription"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pkg", "pkg", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("fields", "fields", tab="Parameters")
        self.add_text_input("drop", "drop", tab="Parameters")
        self.add_text_input("encoding", "encoding", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pkg', 'lib.loc', 'fields', 'drop', 'encoding']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "packageDescription(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPackagenameBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'packageName'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "packageName"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("env", "env", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['env']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "packageName(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPackagestatusBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'packageStatus'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "packageStatus"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("repositories", "repositories", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['lib.loc', 'repositories', 'method', 'type']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "packageStatus(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPackageversionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'packageVersion'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "packageVersion"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pkg", "pkg", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pkg', 'lib.loc']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "packageVersion(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPageBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'page'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "page"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'method']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "page(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPersonBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'person'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "person"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("given", "given", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("middle", "middle", tab="Parameters")
        self.add_text_input("email", "email", tab="Parameters")
        self.add_text_input("role", "role", tab="Parameters")
        self.add_text_input("comment", "comment", tab="Parameters")
        self.add_text_input("first", "first", tab="Parameters")
        self.add_text_input("last", "last", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['given', 'family', 'middle', 'email', 'role', 'comment', 'first', 'last']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "person(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPersonlistBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'personList'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "personList"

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
        chamada = "personList(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPicoBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'pico'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "pico"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_name", "name", tab="Parameters")
        self.add_text_input("file", "file", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['name', 'file']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "pico(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsProcessEventsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'process.events'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "process.events"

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
        chamada = "process.events(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPromptBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'prompt'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "prompt"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("arg_name", "name", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'filename', 'name']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "prompt(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPromptdataBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'promptData'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "promptData"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("arg_name", "name", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'filename', 'name']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "promptData(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPromptimportBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'promptImport'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "promptImport"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("arg_name", "name", tab="Parameters")
        self.add_text_input("importedFrom", "importedFrom", tab="Parameters")
        self.add_text_input("importPage", "importPage", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'filename', 'name', 'importedFrom', 'importPage']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "promptImport(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsPromptpackageBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'promptPackage'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "promptPackage"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("arg_name", "name", tab="Parameters")
        self.add_text_input("final", "final", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['package', 'lib.loc', 'filename', 'name', 'final']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "promptPackage(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRcGetoptionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rc.getOption'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "rc.getOption"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_name", "name", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['name']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "rc.getOption(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRcOptionsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rc.options'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "rc.options"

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
        chamada = "rc.options(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRcSettingsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rc.settings'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "rc.settings"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("ops", "ops", tab="Parameters")
        self.add_text_input("ns", "ns", tab="Parameters")
        self.add_text_input("args", "args", tab="Parameters")
        self.add_text_input("dots", "dots", tab="Parameters")
        self.add_text_input("func", "func", tab="Parameters")
        self.add_text_input("ipck", "ipck", tab="Parameters")
        self.add_text_input("S3", "S3", tab="Parameters")
        self.add_text_input("data", "data", tab="Parameters")
        self.add_text_input("help", "help", tab="Parameters")
        self.add_text_input("argdb", "argdb", tab="Parameters")
        self.add_text_input("fuzzy", "fuzzy", tab="Parameters")
        self.add_text_input("quotes", "quotes", tab="Parameters")
        self.add_text_input("files", "files", tab="Parameters")
        self.add_text_input("backtick", "backtick", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['ops', 'ns', 'args', 'dots', 'func', 'ipck', 'S3', 'data', 'help', 'argdb', 'fuzzy', 'quotes', 'files', 'backtick']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "rc.settings(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRcStatusBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rc.status'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "rc.status"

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
        chamada = "rc.status(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsReadCsvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'read.csv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "read.csv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("header", "header", tab="Parameters")
        self.add_text_input("sep", "sep", tab="Parameters")
        self.add_text_input("quote", "quote", tab="Parameters")
        self.add_text_input("dec", "dec", tab="Parameters")
        self.add_text_input("fill", "fill", tab="Parameters")
        self.add_text_input("comment.char", "comment.char", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'header', 'sep', 'quote', 'dec', 'fill', 'comment.char']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "read.csv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsReadCsv2Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'read.csv2'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "read.csv2"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("header", "header", tab="Parameters")
        self.add_text_input("sep", "sep", tab="Parameters")
        self.add_text_input("quote", "quote", tab="Parameters")
        self.add_text_input("dec", "dec", tab="Parameters")
        self.add_text_input("fill", "fill", tab="Parameters")
        self.add_text_input("comment.char", "comment.char", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'header', 'sep', 'quote', 'dec', 'fill', 'comment.char']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "read.csv2(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsReadDelimBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'read.delim'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "read.delim"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("header", "header", tab="Parameters")
        self.add_text_input("sep", "sep", tab="Parameters")
        self.add_text_input("quote", "quote", tab="Parameters")
        self.add_text_input("dec", "dec", tab="Parameters")
        self.add_text_input("fill", "fill", tab="Parameters")
        self.add_text_input("comment.char", "comment.char", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'header', 'sep', 'quote', 'dec', 'fill', 'comment.char']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "read.delim(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsReadDelim2Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'read.delim2'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "read.delim2"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("header", "header", tab="Parameters")
        self.add_text_input("sep", "sep", tab="Parameters")
        self.add_text_input("quote", "quote", tab="Parameters")
        self.add_text_input("dec", "dec", tab="Parameters")
        self.add_text_input("fill", "fill", tab="Parameters")
        self.add_text_input("comment.char", "comment.char", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'header', 'sep', 'quote', 'dec', 'fill', 'comment.char']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "read.delim2(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsReadDifBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'read.DIF'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "read.DIF"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("header", "header", tab="Parameters")
        self.add_text_input("dec", "dec", tab="Parameters")
        self.add_text_input("numerals", "numerals", tab="Parameters")
        self.add_text_input("row.names", "row.names", tab="Parameters")
        self.add_text_input("col.names", "col.names", tab="Parameters")
        self.add_text_input("as.is", "as.is", tab="Parameters")
        self.add_text_input("na.strings", "na.strings", tab="Parameters")
        self.add_text_input("colClasses", "colClasses", tab="Parameters")
        self.add_text_input("nrows", "nrows", tab="Parameters")
        self.add_text_input("skip", "skip", tab="Parameters")
        self.add_text_input("check.names", "check.names", tab="Parameters")
        self.add_text_input("blank.lines.skip", "blank.lines.skip", tab="Parameters")
        self.add_text_input("stringsAsFactors", "stringsAsFactors", tab="Parameters")
        self.add_text_input("transpose", "transpose", tab="Parameters")
        self.add_text_input("fileEncoding", "fileEncoding", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'header', 'dec', 'numerals', 'row.names', 'col.names', 'as.is', 'na.strings', 'colClasses', 'nrows', 'skip', 'check.names', 'blank.lines.skip', 'stringsAsFactors', 'transpose', 'fileEncoding']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "read.DIF(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsReadFortranBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'read.fortran'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "read.fortran"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("format", "format", tab="Parameters")
        self.add_text_input("as.is", "as.is", tab="Parameters")
        self.add_text_input("colClasses", "colClasses", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'format', 'as.is', 'colClasses']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "read.fortran(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsReadFwfBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'read.fwf'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "read.fwf"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("widths", "widths", tab="Parameters")
        self.add_text_input("header", "header", tab="Parameters")
        self.add_text_input("sep", "sep", tab="Parameters")
        self.add_text_input("skip", "skip", tab="Parameters")
        self.add_text_input("row.names", "row.names", tab="Parameters")
        self.add_text_input("col.names", "col.names", tab="Parameters")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("buffersize", "buffersize", tab="Parameters")
        self.add_text_input("fileEncoding", "fileEncoding", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'widths', 'header', 'sep', 'skip', 'row.names', 'col.names', 'n', 'buffersize', 'fileEncoding']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "read.fwf(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsReadSocketBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'read.socket'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "read.socket"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("socket", "socket", tab="Parameters")
        self.add_text_input("maxlen", "maxlen", tab="Parameters")
        self.add_text_input("loop", "loop", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['socket', 'maxlen', 'loop']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "read.socket(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsReadTableBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'read.table'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "read.table"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("header", "header", tab="Parameters")
        self.add_text_input("sep", "sep", tab="Parameters")
        self.add_text_input("quote", "quote", tab="Parameters")
        self.add_text_input("dec", "dec", tab="Parameters")
        self.add_text_input("numerals", "numerals", tab="Parameters")
        self.add_text_input("row.names", "row.names", tab="Parameters")
        self.add_text_input("col.names", "col.names", tab="Parameters")
        self.add_text_input("as.is", "as.is", tab="Parameters")
        self.add_text_input("tryLogical", "tryLogical", tab="Parameters")
        self.add_text_input("na.strings", "na.strings", tab="Parameters")
        self.add_text_input("colClasses", "colClasses", tab="Parameters")
        self.add_text_input("nrows", "nrows", tab="Parameters")
        self.add_text_input("skip", "skip", tab="Parameters")
        self.add_text_input("check.names", "check.names", tab="Parameters")
        self.add_text_input("fill", "fill", tab="Parameters")
        self.add_text_input("strip.white", "strip.white", tab="Parameters")
        self.add_text_input("blank.lines.skip", "blank.lines.skip", tab="Parameters")
        self.add_text_input("comment.char", "comment.char", tab="Parameters")
        self.add_text_input("allowEscapes", "allowEscapes", tab="Parameters")
        self.add_text_input("flush", "flush", tab="Parameters")
        self.add_text_input("stringsAsFactors", "stringsAsFactors", tab="Parameters")
        self.add_text_input("fileEncoding", "fileEncoding", tab="Parameters")
        self.add_text_input("encoding", "encoding", tab="Parameters")
        self.add_text_input("text", "text", tab="Parameters")
        self.add_text_input("skipNul", "skipNul", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'header', 'sep', 'quote', 'dec', 'numerals', 'row.names', 'col.names', 'as.is', 'tryLogical', 'na.strings', 'colClasses', 'nrows', 'skip', 'check.names', 'fill', 'strip.white', 'blank.lines.skip', 'comment.char', 'allowEscapes', 'flush', 'stringsAsFactors', 'fileEncoding', 'encoding', 'text', 'skipNul']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "read.table(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsReadcitationfileBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'readCitationFile'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "readCitationFile"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("meta", "meta", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'meta']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "readCitationFile(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsReadclipboardBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'readClipboard'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "readClipboard"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("format", "format", tab="Parameters")
        self.add_text_input("raw", "raw", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['format', 'raw']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "readClipboard(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsReadregistryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'readRegistry'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "readRegistry"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("key", "key", tab="Parameters")
        self.add_text_input("hive", "hive", tab="Parameters")
        self.add_text_input("maxdepth", "maxdepth", tab="Parameters")
        self.add_text_input("view", "view", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['key', 'hive', 'maxdepth', 'view']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "readRegistry(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRecoverBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'recover'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "recover"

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
        chamada = "recover(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRelistBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'relist'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "relist"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("flesh", "flesh", tab="Parameters")
        self.add_text_input("skeleton", "skeleton", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['flesh', 'skeleton']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "relist(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRemhashBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'remhash'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "remhash"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("h", "h", tab="Parameters")
        self.add_text_input("key", "key", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['h', 'key']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "remhash(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRemovePackagesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'remove.packages'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "remove.packages"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pkgs", "pkgs", tab="Parameters")
        self.add_text_input("lib", "lib", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pkgs', 'lib']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "remove.packages(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRemovesourceBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'removeSource'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "removeSource"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("fn", "fn", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['fn']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "removeSource(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRprofBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'Rprof'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "Rprof"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("append", "append", tab="Parameters")
        self.add_text_input("interval", "interval", tab="Parameters")
        self.add_text_input("memory.profiling", "memory.profiling", tab="Parameters")
        self.add_text_input("gc.profiling", "gc.profiling", tab="Parameters")
        self.add_text_input("line.profiling", "line.profiling", tab="Parameters")
        self.add_text_input("filter.callframes", "filter.callframes", tab="Parameters")
        self.add_text_input("numfiles", "numfiles", tab="Parameters")
        self.add_text_input("bufsize", "bufsize", tab="Parameters")
        self.add_text_input("event", "event", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['filename', 'append', 'interval', 'memory.profiling', 'gc.profiling', 'line.profiling', 'filter.callframes', 'numfiles', 'bufsize', 'event']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "Rprof(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRprofmemBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'Rprofmem'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "Rprofmem"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("append", "append", tab="Parameters")
        self.add_text_input("threshold", "threshold", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['filename', 'append', 'threshold']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "Rprofmem(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRshowdocBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RShowDoc'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RShowDoc"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("what", "what", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("package", "package", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['what', 'type', 'package']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RShowDoc(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRsitesearchBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RSiteSearch'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RSiteSearch"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("string", "string", tab="Parameters")
        self.add_text_input("restrict", "restrict", tab="Parameters")
        self.add_text_input("format", "format", tab="Parameters")
        self.add_text_input("sortby", "sortby", tab="Parameters")
        self.add_text_input("matchesPerPage", "matchesPerPage", tab="Parameters")
        self.add_text_input("words", "words", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['string', 'restrict', 'format', 'sortby', 'matchesPerPage', 'words']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RSiteSearch(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRtagsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rtags'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "rtags"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("path", "path", tab="Parameters")
        self.add_text_input("pattern", "pattern", tab="Parameters")
        self.add_text_input("recursive", "recursive", tab="Parameters")
        self.add_text_input("src", "src", tab="Parameters")
        self.add_text_input("keep.re", "keep.re", tab="Parameters")
        self.add_text_input("ofile", "ofile", tab="Parameters")
        self.add_text_input("append", "append", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['path', 'pattern', 'recursive', 'src', 'keep.re', 'ofile', 'append', 'verbose', 'type']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "rtags(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRtangleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'Rtangle'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "Rtangle"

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
        chamada = "Rtangle(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRtanglefinishBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RtangleFinish'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RtangleFinish"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("error", "error", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'error']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RtangleFinish(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRtangleruncodeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RtangleRuncode'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RtangleRuncode"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("chunk", "chunk", tab="Parameters")
        self.add_text_input("options", "options", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'chunk', 'options']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RtangleRuncode(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRtanglesetupBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RtangleSetup'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RtangleSetup"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("syntax", "syntax", tab="Parameters")
        self.add_text_input("output", "output", tab="Parameters")
        self.add_text_input("annotate", "annotate", tab="Parameters")
        self.add_text_input("split", "split", tab="Parameters")
        self.add_text_input("quiet", "quiet", tab="Parameters")
        self.add_text_input("drop.evalFALSE", "drop.evalFALSE", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'syntax', 'output', 'annotate', 'split', 'quiet', 'drop.evalFALSE']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RtangleSetup(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRtanglewritedocBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RtangleWritedoc'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RtangleWritedoc"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("chunk", "chunk", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'chunk']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RtangleWritedoc(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRweavechunkprefixBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RweaveChunkPrefix'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RweaveChunkPrefix"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("options", "options", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['options']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RweaveChunkPrefix(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRweaveevalwithoptBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RweaveEvalWithOpt'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RweaveEvalWithOpt"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("expr", "expr", tab="Parameters")
        self.add_text_input("options", "options", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['expr', 'options']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RweaveEvalWithOpt(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRweavelatexBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RweaveLatex'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RweaveLatex"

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
        chamada = "RweaveLatex(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRweavelatexfinishBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RweaveLatexFinish'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RweaveLatexFinish"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("error", "error", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'error']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RweaveLatexFinish(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRweavelatexoptionsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RweaveLatexOptions'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RweaveLatexOptions"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("options", "options", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['options']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RweaveLatexOptions(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRweavelatexsetupBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RweaveLatexSetup'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RweaveLatexSetup"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("syntax", "syntax", tab="Parameters")
        self.add_text_input("output", "output", tab="Parameters")
        self.add_text_input("quiet", "quiet", tab="Parameters")
        self.add_text_input("debug", "debug", tab="Parameters")
        self.add_text_input("stylepath", "stylepath", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'syntax', 'output', 'quiet', 'debug', 'stylepath']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RweaveLatexSetup(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRweavelatexwritedocBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RweaveLatexWritedoc'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RweaveLatexWritedoc"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("object", "object", tab="Parameters")
        self.add_text_input("chunk", "chunk", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['object', 'chunk']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RweaveLatexWritedoc(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsRweavetrystopBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'RweaveTryStop'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "RweaveTryStop"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("err", "err", tab="Parameters")
        self.add_text_input("options", "options", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['err', 'options']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "RweaveTryStop(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSavehistoryBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'savehistory'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "savehistory"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("file", "file", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "savehistory(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class UtilsSelectListBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'select.list'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "select.list"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("data")
        self.add_text_input("choices", "choices", tab="Parameters")
        self.add_text_input("preselect", "preselect", tab="Parameters")
        self.add_text_input("multiple", "multiple", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")
        self.add_text_input("graphics", "graphics", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['choices', 'preselect', 'multiple', 'title', 'graphics']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "select.list(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSessioninfoBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'sessionInfo'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "sessionInfo"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("package", "package", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['package']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "sessionInfo(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSetbreakpointBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'setBreakpoint'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "setBreakpoint"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("srcfile", "srcfile", tab="Parameters")
        self.add_text_input("line", "line", tab="Parameters")
        self.add_text_input("nameonly", "nameonly", tab="Parameters")
        self.add_text_input("envir", "envir", tab="Parameters")
        self.add_text_input("lastenv", "lastenv", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("tracer", "tracer", tab="Parameters")
        self.add_text_input("print", "print", tab="Parameters")
        self.add_text_input("clear", "clear", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['srcfile', 'line', 'nameonly', 'envir', 'lastenv', 'verbose', 'tracer', 'print', 'clear']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "setBreakpoint(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSethashBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'sethash'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "sethash"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("h", "h", tab="Parameters")
        self.add_text_input("key", "key", tab="Parameters")
        self.add_text_input("value", "value", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['h', 'key', 'value']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "sethash(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSetinternet2Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'setInternet2'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "setInternet2"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("use", "use", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['use']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "setInternet2(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSetrepositoriesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'setRepositories'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "setRepositories"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("graphics", "graphics", tab="Parameters")
        self.add_text_input("ind", "ind", tab="Parameters")
        self.add_text_input("addURLs", "addURLs", tab="Parameters")
        self.add_text_input("arg_name", "name", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['graphics', 'ind', 'addURLs', 'name']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "setRepositories(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSetstatusbarBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'setStatusBar'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "setStatusBar"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("text", "text", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['text']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "setStatusBar(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class UtilsSettxtprogressbarBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'setTxtProgressBar'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "setTxtProgressBar"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("pb", "pb", tab="Parameters")
        self.add_text_input("value", "value", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")
        self.add_text_input("label", "label", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pb', 'value', 'title', 'label']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "setTxtProgressBar(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class UtilsSetwindowtitleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'setWindowTitle'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "setWindowTitle"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("suffix", "suffix", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['suffix', 'title']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "setWindowTitle(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSetwinprogressbarBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'setWinProgressBar'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "setWinProgressBar"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("pb", "pb", tab="Parameters")
        self.add_text_input("value", "value", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")
        self.add_text_input("label", "label", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pb', 'value', 'title', 'label']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "setWinProgressBar(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class UtilsShortpathnameBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'shortPathName'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "shortPathName"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("path", "path", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['path']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "shortPathName(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsStackBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'stack'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "stack"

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
        chamada = "stack(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsStangleBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'Stangle'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "Stangle"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("driver", "driver", tab="Parameters")
        self.add_text_input("syntax", "syntax", tab="Parameters")
        self.add_text_input("encoding", "encoding", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'driver', 'syntax', 'encoding']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "Stangle(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsStrBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'str'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "str"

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
        chamada = "str(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsStrcaptureBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'strcapture'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "strcapture"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("pattern", "pattern", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("proto", "proto", tab="Parameters")
        self.add_text_input("perl", "perl", tab="Parameters")
        self.add_text_input("useBytes", "useBytes", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['pattern', 'x', 'proto', 'perl', 'useBytes']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "strcapture(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsStroptionsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'strOptions'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "strOptions"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("strict.width", "strict.width", tab="Parameters")
        self.add_text_input("digits.d", "digits.d", tab="Parameters")
        self.add_text_input("vec.len", "vec.len", tab="Parameters")
        self.add_text_input("list.len", "list.len", tab="Parameters")
        self.add_text_input("deparse.lines", "deparse.lines", tab="Parameters")
        self.add_text_input("drop.deparse.attr", "drop.deparse.attr", tab="Parameters")
        self.add_text_input("formatNum", "formatNum", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['strict.width', 'digits.d', 'vec.len', 'list.len', 'deparse.lines', 'drop.deparse.attr', 'formatNum']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "strOptions(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSummaryrprofBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'summaryRprof'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "summaryRprof"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("chunksize", "chunksize", tab="Parameters")
        self.add_text_input("memory", "memory", tab="Parameters")
        self.add_text_input("lines", "lines", tab="Parameters")
        self.add_text_input("index", "index", tab="Parameters")
        self.add_text_input("diff", "diff", tab="Parameters")
        self.add_text_input("exclude", "exclude", tab="Parameters")
        self.add_text_input("basenames", "basenames", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['filename', 'chunksize', 'memory', 'lines', 'index', 'diff', 'exclude', 'basenames']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "summaryRprof(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSuppressforeigncheckBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'suppressForeignCheck'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "suppressForeignCheck"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("names", "names", tab="Parameters")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("add", "add", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['names', 'package', 'add']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "suppressForeignCheck(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSweaveBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'Sweave'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "Sweave"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("driver", "driver", tab="Parameters")
        self.add_text_input("syntax", "syntax", tab="Parameters")
        self.add_text_input("encoding", "encoding", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'driver', 'syntax', 'encoding']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "Sweave(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSweavehooksBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'SweaveHooks'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "SweaveHooks"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("options", "options", tab="Parameters")
        self.add_text_input("run", "run", tab="Parameters")
        self.add_text_input("envir", "envir", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['options', 'run', 'envir']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "SweaveHooks(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsSweavesyntconvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'SweaveSyntConv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "SweaveSyntConv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("syntax", "syntax", tab="Parameters")
        self.add_text_input("output", "output", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'syntax', 'output']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "SweaveSyntConv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsTailBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'tail'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "tail"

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
        chamada = "tail(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsTailMatrixBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'tail.matrix'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "tail.matrix"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("keepnums", "keepnums", tab="Parameters")
        self.add_text_input("addrownums", "addrownums", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'n', 'keepnums', 'addrownums']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "tail.matrix(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsTarBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'tar'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "tar"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("tarfile", "tarfile", tab="Parameters")
        self.add_text_input("files", "files", tab="Parameters")
        self.add_text_input("compression", "compression", tab="Parameters")
        self.add_text_input("compression_level", "compression_level", tab="Parameters")
        self.add_text_input("tar", "tar", tab="Parameters")
        self.add_text_input("extra_flags", "extra_flags", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['tarfile', 'files', 'compression', 'compression_level', 'tar', 'extra_flags']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "tar(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsTimestampBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'timestamp'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "timestamp"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("stamp", "stamp", tab="Parameters")
        self.add_text_input("prefix", "prefix", tab="Parameters")
        self.add_text_input("suffix", "suffix", tab="Parameters")
        self.add_text_input("quiet", "quiet", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['stamp', 'prefix', 'suffix', 'quiet']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "timestamp(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsTobibtexBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'toBibtex'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "toBibtex"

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
        chamada = "toBibtex(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsTolatexBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'toLatex'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "toLatex"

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
        chamada = "toLatex(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsTxtprogressbarBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'txtProgressBar'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "txtProgressBar"
    ARG_PROPERTY_MAP = {'width': 'arg_width'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("min", "min", tab="Parameters")
        self.add_text_input("max", "max", tab="Parameters")
        self.add_text_input("initial", "initial", tab="Parameters")
        self.add_text_input("char", "char", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")
        self.add_text_input("label", "label", tab="Parameters")
        self.add_text_input("style", "style", tab="Parameters")
        self.add_text_input("file", "file", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['min', 'max', 'initial', 'char', 'width', 'title', 'label', 'style', 'file']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "txtProgressBar(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class UtilsTypeConvertBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'type.convert'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "type.convert"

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
        chamada = "type.convert(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsTyphashBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'typhash'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "typhash"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("h", "h", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['h']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "typhash(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsUndebugcallBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'undebugcall'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "undebugcall"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("call", "call", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['call']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "undebugcall(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsUnstackBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'unstack'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "unstack"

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
        chamada = "unstack(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsUntarBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'untar'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "untar"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("tarfile", "tarfile", tab="Parameters")
        self.add_text_input("files", "files", tab="Parameters")
        self.add_text_input("list", "list", tab="Parameters")
        self.add_text_input("exdir", "exdir", tab="Parameters")
        self.add_text_input("compressed", "compressed", tab="Parameters")
        self.add_text_input("extras", "extras", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")
        self.add_text_input("restore_times", "restore_times", tab="Parameters")
        self.add_text_input("support_old_tars", "support_old_tars", tab="Parameters")
        self.add_text_input("tar", "tar", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['tarfile', 'files', 'list', 'exdir', 'compressed', 'extras', 'verbose', 'restore_times', 'support_old_tars', 'tar']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "untar(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsUnzipBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'unzip'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "unzip"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("zipfile", "zipfile", tab="Parameters")
        self.add_text_input("files", "files", tab="Parameters")
        self.add_text_input("list", "list", tab="Parameters")
        self.add_text_input("overwrite", "overwrite", tab="Parameters")
        self.add_text_input("junkpaths", "junkpaths", tab="Parameters")
        self.add_text_input("exdir", "exdir", tab="Parameters")
        self.add_text_input("unzip", "unzip", tab="Parameters")
        self.add_text_input("setTimes", "setTimes", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['zipfile', 'files', 'list', 'overwrite', 'junkpaths', 'exdir', 'unzip', 'setTimes']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "unzip(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsUpdatePackagesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'update.packages'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "update.packages"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("repos", "repos", tab="Parameters")
        self.add_text_input("contriburl", "contriburl", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("instlib", "instlib", tab="Parameters")
        self.add_text_input("ask", "ask", tab="Parameters")
        self.add_text_input("available", "available", tab="Parameters")
        self.add_text_input("oldPkgs", "oldPkgs", tab="Parameters")
        self.add_text_input("checkBuilt", "checkBuilt", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['lib.loc', 'repos', 'contriburl', 'method', 'instlib', 'ask', 'available', 'oldPkgs', 'checkBuilt', 'type']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "update.packages(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsUpgradeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'upgrade'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "upgrade"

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
        chamada = "upgrade(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsUrlShowBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'url.show'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "url.show"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("url", "url", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("delete.file", "delete.file", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['url', 'title', 'file', 'delete.file', 'method']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "url.show(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsUrldecodeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'URLdecode'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "URLdecode"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("URL", "URL", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['URL']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "URLdecode(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsUrlencodeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'URLencode'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "URLencode"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("URL", "URL", tab="Parameters")
        self.add_text_input("reserved", "reserved", tab="Parameters")
        self.add_text_input("repeated", "repeated", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['URL', 'reserved', 'repeated']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "URLencode(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsViBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'vi'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "vi"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_name", "name", tab="Parameters")
        self.add_text_input("file", "file", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['name', 'file']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "vi(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsViewBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'View'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "View"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'title']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "View(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsVignetteBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'vignette'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "vignette"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("topic", "topic", tab="Parameters")
        self.add_text_input("package", "package", tab="Parameters")
        self.add_text_input("lib.loc", "lib.loc", tab="Parameters")
        self.add_text_input("all", "all", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['topic', 'package', 'lib.loc', 'all']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "vignette(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWarnerrlistBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'warnErrList'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "warnErrList"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("warn", "warn", tab="Parameters")
        self.add_text_input("errValue", "errValue", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'warn', 'errValue']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "warnErrList(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWinVersionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'win.version'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "win.version"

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
        chamada = "win.version(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWindialogBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'winDialog'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "winDialog"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("message", "message", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['type', 'message']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "winDialog(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWindialogstringBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'winDialogString'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "winDialogString"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("message", "message", tab="Parameters")
        self.add_text_input("default", "default", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['message', 'default']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "winDialogString(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWinmenuaddBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'winMenuAdd'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "winMenuAdd"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("menuname", "menuname", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['menuname']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "winMenuAdd(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWinmenuadditemBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'winMenuAddItem'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "winMenuAddItem"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("menuname", "menuname", tab="Parameters")
        self.add_text_input("itemname", "itemname", tab="Parameters")
        self.add_text_input("action", "action", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['menuname', 'itemname', 'action']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "winMenuAddItem(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWinmenudelBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'winMenuDel'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "winMenuDel"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("menuname", "menuname", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['menuname']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "winMenuDel(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWinmenudelitemBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'winMenuDelItem'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "winMenuDelItem"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("menuname", "menuname", tab="Parameters")
        self.add_text_input("itemname", "itemname", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['menuname', 'itemname']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "winMenuDelItem(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWinmenuitemsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'winMenuItems'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "winMenuItems"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("menuname", "menuname", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['menuname']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "winMenuItems(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWinmenunamesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'winMenuNames'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "winMenuNames"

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
        chamada = "winMenuNames(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWinprogressbarBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'winProgressBar'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "winProgressBar"
    ARG_PROPERTY_MAP = {'width': 'arg_width'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("title", "title", tab="Parameters")
        self.add_text_input("label", "label", tab="Parameters")
        self.add_text_input("min", "min", tab="Parameters")
        self.add_text_input("max", "max", tab="Parameters")
        self.add_text_input("initial", "initial", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['title', 'label', 'min', 'max', 'initial', 'width']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "winProgressBar(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class UtilsWriteCsvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'write.csv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "write.csv"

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
        chamada = "write.csv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWriteCsv2Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'write.csv2'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "write.csv2"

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
        chamada = "write.csv2(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWriteSocketBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'write.socket'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "write.socket"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("socket", "socket", tab="Parameters")
        self.add_text_input("string", "string", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['socket', 'string']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "write.socket(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWriteTableBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'write.table'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "write.table"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("append", "append", tab="Parameters")
        self.add_text_input("quote", "quote", tab="Parameters")
        self.add_text_input("sep", "sep", tab="Parameters")
        self.add_text_input("eol", "eol", tab="Parameters")
        self.add_text_input("na", "na", tab="Parameters")
        self.add_text_input("dec", "dec", tab="Parameters")
        self.add_text_input("row.names", "row.names", tab="Parameters")
        self.add_text_input("col.names", "col.names", tab="Parameters")
        self.add_text_input("qmethod", "qmethod", tab="Parameters")
        self.add_text_input("fileEncoding", "fileEncoding", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'file', 'append', 'quote', 'sep', 'eol', 'na', 'dec', 'row.names', 'col.names', 'qmethod', 'fileEncoding']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "write.table(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsWriteclipboardBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'writeClipboard'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "writeClipboard"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("str", "str", tab="Parameters")
        self.add_text_input("format", "format", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['str', 'format']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "writeClipboard(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsXeditBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'xedit'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "xedit"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_name", "name", tab="Parameters")
        self.add_text_input("file", "file", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['name', 'file']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "xedit(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsXemacsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'xemacs'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "xemacs"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_name", "name", tab="Parameters")
        self.add_text_input("file", "file", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['name', 'file']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "xemacs(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsZipBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'zip'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "zip"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("zipfile", "zipfile", tab="Parameters")
        self.add_text_input("files", "files", tab="Parameters")
        self.add_text_input("flags", "flags", tab="Parameters")
        self.add_text_input("extras", "extras", tab="Parameters")
        self.add_text_input("zip", "zip", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['zipfile', 'files', 'flags', 'extras', 'zip']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "zip(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class UtilsZipUnpackBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'zip.unpack'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    """

    NODE_NAME = "zip.unpack"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("zipname", "zipname", tab="Parameters")
        self.add_text_input("dest", "dest", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['zipname', 'dest']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "zip.unpack(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"