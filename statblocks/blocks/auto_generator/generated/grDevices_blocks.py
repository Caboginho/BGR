"""
Autor: George Silva Alves
Data: 23/03/2026
Descricao: Blocos auto-gerados a partir de funcoes do pacote R 'grDevices'.

Este arquivo eh gerado automaticamente. Se voce precisar alterar o comportamento, edite o gerador em 'blocks/auto_generator/r_block_generator.py'.
"""

from __future__ import annotations

# Importa o BaseBlock do StatBlocks.
from statblocks.core.base_block import BaseBlock


class GrdevicesAdjustcolorBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'adjustcolor'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "adjustcolor"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("col", "col", text='"blue"', tab="Parameters")
        self.add_text_input("alpha.f", "alpha.f", tab="Parameters")
        self.add_text_input("red.f", "red.f", tab="Parameters")
        self.add_text_input("green.f", "green.f", tab="Parameters")
        self.add_text_input("blue.f", "blue.f", tab="Parameters")
        self.add_text_input("offset", "offset", tab="Parameters")
        self.add_text_input("transform", "transform", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['col', 'alpha.f', 'red.f', 'green.f', 'blue.f', 'offset', 'transform']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "adjustcolor(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesAsGraphicsannotBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'as.graphicsAnnot'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "as.graphicsAnnot"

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
        chamada = "as.graphicsAnnot(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesAsRasterBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'as.raster'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "as.raster"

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
        chamada = "as.raster(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesAxisticksBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'axisTicks'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "axisTicks"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("usr", "usr", tab="Parameters")
        self.add_text_input("log", "log", tab="Parameters")
        self.add_text_input("axp", "axp", tab="Parameters")
        self.add_text_input("nint", "nint", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['usr', 'log', 'axp', 'nint']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "axisTicks(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesBitmapBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bitmap'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "bitmap"
    ARG_PROPERTY_MAP = {'height': 'arg_height', 'width': 'arg_width'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("res", "res", tab="Parameters")
        self.add_text_input("units", "units", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("taa", "taa", tab="Parameters")
        self.add_text_input("gaa", "gaa", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'type', 'height', 'width', 'res', 'units', 'pointsize', 'taa', 'gaa']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "bitmap(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesBmpBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bmp'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "bmp"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("units", "units", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("res", "res", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("restoreConsole", "restoreConsole", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("antialias", "antialias", tab="Parameters")
        self.add_text_input("symbolfamily", "symbolfamily", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['filename', 'width', 'height', 'units', 'pointsize', 'bg', 'res', 'family', 'restoreConsole', 'type', 'antialias', 'symbolfamily']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "bmp(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesBoxplotStatsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'boxplot.stats'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "boxplot.stats"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("coef", "coef", tab="Parameters")
        self.add_text_input("do.conf", "do.conf", tab="Parameters")
        self.add_text_input("do.out", "do.out", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'coef', 'do.conf', 'do.out']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "boxplot.stats(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class GrdevicesBringtotopBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'bringToTop'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "bringToTop"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("which", "which", tab="Parameters")
        self.add_text_input("stay", "stay", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['which', 'stay']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "bringToTop(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesCairoPdfBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cairo_pdf'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cairo_pdf"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("onefile", "onefile", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("antialias", "antialias", tab="Parameters")
        self.add_text_input("fallback_resolution", "fallback_resolution", tab="Parameters")
        self.add_text_input("symbolfamily", "symbolfamily", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['filename', 'width', 'height', 'pointsize', 'onefile', 'family', 'bg', 'antialias', 'fallback_resolution', 'symbolfamily']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "cairo_pdf(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesCairoPsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cairo_ps'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cairo_ps"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("onefile", "onefile", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("antialias", "antialias", tab="Parameters")
        self.add_text_input("fallback_resolution", "fallback_resolution", tab="Parameters")
        self.add_text_input("symbolfamily", "symbolfamily", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['filename', 'width', 'height', 'pointsize', 'onefile', 'family', 'bg', 'antialias', 'fallback_resolution', 'symbolfamily']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "cairo_ps(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesCairosymbolfontBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cairoSymbolFont'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cairoSymbolFont"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("usePUA", "usePUA", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['family', 'usePUA']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "cairoSymbolFont(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesCheckOptionsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'check.options'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "check.options"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("new", "new", tab="Parameters")
        self.add_text_input("name.opt", "name.opt", tab="Parameters")
        self.add_text_input("reset", "reset", tab="Parameters")
        self.add_text_input("assign.opt", "assign.opt", tab="Parameters")
        self.add_text_input("envir", "envir", tab="Parameters")
        self.add_text_input("check.attributes", "check.attributes", tab="Parameters")
        self.add_text_input("override.check", "override.check", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['new', 'name.opt', 'reset', 'assign.opt', 'envir', 'check.attributes', 'override.check']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "check.options(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesChullBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'chull'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "chull"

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
        chamada = "chull(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesCidfontBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'CIDFont'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "CIDFont"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("cmap", "cmap", tab="Parameters")
        self.add_text_input("cmapEncoding", "cmapEncoding", tab="Parameters")
        self.add_text_input("pdfresource", "pdfresource", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['family', 'cmap', 'cmapEncoding', 'pdfresource']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "CIDFont(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesCmBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cm'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cm"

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
        chamada = "cm(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesCmColorsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'cm.colors'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "cm.colors"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")
        self.add_text_input("rev", "rev", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'alpha', 'rev']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "cm.colors(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesCol2rgbBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'col2rgb'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "col2rgb"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("col", "col", text='"blue"', tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['col', 'alpha']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "col2rgb(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesColorconverterBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'colorConverter'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "colorConverter"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("toXYZ", "toXYZ", tab="Parameters")
        self.add_text_input("fromXYZ", "fromXYZ", tab="Parameters")
        self.add_text_input("arg_name", "name", tab="Parameters")
        self.add_text_input("white", "white", tab="Parameters")
        self.add_text_input("vectorized", "vectorized", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['toXYZ', 'fromXYZ', 'name', 'white', 'vectorized']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "colorConverter(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesColorrampBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'colorRamp'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "colorRamp"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("colors", "colors", tab="Parameters")
        self.add_text_input("bias", "bias", tab="Parameters")
        self.add_text_input("space", "space", tab="Parameters")
        self.add_text_input("interpolate", "interpolate", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['colors', 'bias', 'space', 'interpolate', 'alpha']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "colorRamp(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesColorramppaletteBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'colorRampPalette'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "colorRampPalette"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("colors", "colors", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['colors']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "colorRampPalette(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesColorsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'colors'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "colors"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("distinct", "distinct", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['distinct']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "colors(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesColoursBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'colours'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "colours"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("distinct", "distinct", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['distinct']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "colours(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesContourlinesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'contourLines'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "contourLines"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("z", "z", tab="Parameters")
        self.add_text_input("nlevels", "nlevels", tab="Parameters")
        self.add_text_input("levels", "levels", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'z', 'nlevels', 'levels']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "contourLines(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesConvertcolorBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'convertColor'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "convertColor"
    ARG_PROPERTY_MAP = {'color': 'arg_color'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_color", "color", tab="Parameters")
        self.add_text_input("from", "from", tab="Parameters")
        self.add_text_input("to", "to", tab="Parameters")
        self.add_text_input("from.ref.white", "from.ref.white", tab="Parameters")
        self.add_text_input("to.ref.white", "to.ref.white", tab="Parameters")
        self.add_text_input("scale.in", "scale.in", tab="Parameters")
        self.add_text_input("scale.out", "scale.out", tab="Parameters")
        self.add_text_input("clip", "clip", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['color', 'from', 'to', 'from.ref.white', 'to.ref.white', 'scale.in', 'scale.out', 'clip']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "convertColor(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDenscolsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'densCols'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "densCols"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("nbin", "nbin", tab="Parameters")
        self.add_text_input("bandwidth", "bandwidth", tab="Parameters")
        self.add_text_input("colramp", "colramp", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'nbin', 'bandwidth', 'colramp']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "densCols(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevCapabilitiesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.capabilities'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.capabilities"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("what", "what", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['what']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dev.capabilities(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevCaptureBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.capture'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.capture"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("native", "native", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['native']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dev.capture(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevControlBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.control'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.control"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("displaylist", "displaylist", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['displaylist']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dev.control(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevCopyBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.copy'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.copy"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("device", "device", tab="Parameters")
        self.add_text_input("which", "which", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['device', 'which']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dev.copy(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevCopy2epsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.copy2eps'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.copy2eps"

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
        chamada = "dev.copy2eps(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevCopy2pdfBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.copy2pdf'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.copy2pdf"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("out.type", "out.type", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['out.type']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dev.copy2pdf(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevCurBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.cur'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.cur"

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
        chamada = "dev.cur(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevFlushBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.flush'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.flush"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("level", "level", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['level']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dev.flush(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevHoldBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.hold'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.hold"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("level", "level", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['level']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dev.hold(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevInteractiveBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.interactive'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.interactive"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("orNone", "orNone", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['orNone']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dev.interactive(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevListBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.list'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.list"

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
        chamada = "dev.list(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevNewBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.new'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.new"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("noRStudioGD", "noRStudioGD", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['noRStudioGD']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dev.new(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevNextBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.next'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.next"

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
        chamada = "dev.next(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevOffBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.off'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.off"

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
        chamada = "dev.off(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevPrevBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.prev'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.prev"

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
        chamada = "dev.prev(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevPrintBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.print'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.print"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("device", "device", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['device']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dev.print(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevSetBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.set'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.set"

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
        chamada = "dev.set(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevSizeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev.size'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev.size"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("units", "units", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['units']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dev.size(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDev2bitmapBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'dev2bitmap'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "dev2bitmap"
    ARG_PROPERTY_MAP = {'height': 'arg_height', 'width': 'arg_width'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("res", "res", tab="Parameters")
        self.add_text_input("units", "units", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("method", "method", tab="Parameters")
        self.add_text_input("taa", "taa", tab="Parameters")
        self.add_text_input("gaa", "gaa", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'type', 'height', 'width', 'res', 'units', 'pointsize', 'method', 'taa', 'gaa']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "dev2bitmap(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDevasknewpageBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'devAskNewPage'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "devAskNewPage"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("ask", "ask", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['ask']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "devAskNewPage(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesDeviceisinteractiveBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'deviceIsInteractive'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "deviceIsInteractive"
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
        chamada = "deviceIsInteractive(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesEmbedfontsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'embedFonts'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "embedFonts"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("format", "format", tab="Parameters")
        self.add_text_input("outfile", "outfile", tab="Parameters")
        self.add_text_input("fontpaths", "fontpaths", tab="Parameters")
        self.add_text_input("options", "options", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'format', 'outfile', 'fontpaths', 'options']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "embedFonts(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesEmbedglyphsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'embedGlyphs'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "embedGlyphs"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("glyphInfo", "glyphInfo", tab="Parameters")
        self.add_text_input("outfile", "outfile", tab="Parameters")
        self.add_text_input("options", "options", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'glyphInfo', 'outfile', 'options']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "embedGlyphs(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesExtendrangeBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'extendrange'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "extendrange"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("r", "r", tab="Parameters")
        self.add_text_input("f", "f", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'r', 'f']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "extendrange(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGetgraphicseventBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getGraphicsEvent'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "getGraphicsEvent"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("prompt", "prompt", tab="Parameters")
        self.add_text_input("onMouseDown", "onMouseDown", tab="Parameters")
        self.add_text_input("onMouseMove", "onMouseMove", tab="Parameters")
        self.add_text_input("onMouseUp", "onMouseUp", tab="Parameters")
        self.add_text_input("onKeybd", "onKeybd", tab="Parameters")
        self.add_text_input("onIdle", "onIdle", tab="Parameters")
        self.add_text_input("consolePrompt", "consolePrompt", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['prompt', 'onMouseDown', 'onMouseMove', 'onMouseUp', 'onKeybd', 'onIdle', 'consolePrompt']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "getGraphicsEvent(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGetgraphicseventenvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'getGraphicsEventEnv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "getGraphicsEventEnv"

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
        chamada = "getGraphicsEventEnv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGlyphanchorBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glyphAnchor'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "glyphAnchor"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("value", "value", tab="Parameters")
        self.add_text_input("label", "label", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['value', 'label']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "glyphAnchor(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGlyphfontBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glyphFont'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "glyphFont"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("index", "index", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("weight", "weight", tab="Parameters")
        self.add_text_input("style", "style", tab="Parameters")
        self.add_text_input("PSname", "PSname", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'index', 'family', 'weight', 'style', 'PSname']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "glyphFont(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGlyphfontlistBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glyphFontList'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "glyphFontList"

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
        chamada = "glyphFontList(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGlyphheightBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glyphHeight'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "glyphHeight"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("h", "h", tab="Parameters")
        self.add_text_input("label", "label", tab="Parameters")
        self.add_text_input("bottom", "bottom", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['h', 'label', 'bottom']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "glyphHeight(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGlyphheightbottomBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glyphHeightBottom'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "glyphHeightBottom"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("h", "h", tab="Parameters")
        self.add_text_input("label", "label", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['h', 'label']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "glyphHeightBottom(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGlyphinfoBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glyphInfo'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "glyphInfo"
    ARG_PROPERTY_MAP = {'id': 'arg_id', 'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_id", "id", tab="Parameters")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("font", "font", tab="Parameters")
        self.add_text_input("size", "size", tab="Parameters")
        self.add_text_input("fontList", "fontList", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("hAnchor", "hAnchor", tab="Parameters")
        self.add_text_input("vAnchor", "vAnchor", tab="Parameters")
        self.add_text_input("col", "col", text='"blue"', tab="Parameters")
        self.add_text_input("rot", "rot", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['id', 'x', 'y', 'font', 'size', 'fontList', 'width', 'height', 'hAnchor', 'vAnchor', 'col', 'rot']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "glyphInfo(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGlyphjustBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glyphJust'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "glyphJust"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("just", "just", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['just']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "glyphJust(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGlyphwidthBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glyphWidth'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "glyphWidth"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("w", "w", tab="Parameters")
        self.add_text_input("label", "label", tab="Parameters")
        self.add_text_input("left", "left", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['w', 'label', 'left']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "glyphWidth(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGlyphwidthleftBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'glyphWidthLeft'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "glyphWidthLeft"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("w", "w", tab="Parameters")
        self.add_text_input("label", "label", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['w', 'label']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "glyphWidthLeft(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGraphicsOffBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'graphics.off'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "graphics.off"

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
        chamada = "graphics.off(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGrayBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gray'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gray"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("level", "level", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['level', 'alpha']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "gray(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGrayColorsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'gray.colors'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "gray.colors"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("start", "start", tab="Parameters")
        self.add_text_input("end", "end", tab="Parameters")
        self.add_text_input("gamma", "gamma", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")
        self.add_text_input("rev", "rev", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'start', 'end', 'gamma', 'alpha', 'rev']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "gray.colors(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGreyBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'grey'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "grey"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("level", "level", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['level', 'alpha']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "grey(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGreyColorsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'grey.colors'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "grey.colors"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("start", "start", tab="Parameters")
        self.add_text_input("end", "end", tab="Parameters")
        self.add_text_input("gamma", "gamma", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")
        self.add_text_input("rev", "rev", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'start', 'end', 'gamma', 'alpha', 'rev']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "grey.colors(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesGrsoftversionBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'grSoftVersion'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "grSoftVersion"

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
        chamada = "grSoftVersion(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesHclBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hcl'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "hcl"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("h", "h", tab="Parameters")
        self.add_text_input("c", "c", tab="Parameters")
        self.add_text_input("l", "l", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")
        self.add_text_input("fixup", "fixup", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['h', 'c', 'l', 'alpha', 'fixup']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "hcl(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesHclColorsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hcl.colors'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "hcl.colors"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("palette", "palette", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")
        self.add_text_input("rev", "rev", tab="Parameters")
        self.add_text_input("fixup", "fixup", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'palette', 'alpha', 'rev', 'fixup']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "hcl.colors(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesHclPalsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hcl.pals'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "hcl.pals"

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
        chamada = "hcl.pals(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesHeatColorsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'heat.colors'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "heat.colors"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")
        self.add_text_input("rev", "rev", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'alpha', 'rev']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "heat.colors(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class GrdevicesHsvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'hsv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "hsv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("h", "h", tab="Parameters")
        self.add_text_input("s", "s", tab="Parameters")
        self.add_text_input("v", "v", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['h', 's', 'v', 'alpha']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "hsv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesIsRasterBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'is.raster'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "is.raster"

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
        chamada = "is.raster(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesJpegBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'jpeg'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "jpeg"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("units", "units", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("quality", "quality", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("res", "res", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("restoreConsole", "restoreConsole", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("antialias", "antialias", tab="Parameters")
        self.add_text_input("symbolfamily", "symbolfamily", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['filename', 'width', 'height', 'units', 'pointsize', 'quality', 'bg', 'res', 'family', 'restoreConsole', 'type', 'antialias', 'symbolfamily']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "jpeg(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesMakeRgbBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'make.rgb'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "make.rgb"
    ARG_PROPERTY_MAP = {'name': 'arg_name'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("red", "red", tab="Parameters")
        self.add_text_input("green", "green", tab="Parameters")
        self.add_text_input("blue", "blue", tab="Parameters")
        self.add_text_input("arg_name", "name", tab="Parameters")
        self.add_text_input("white", "white", tab="Parameters")
        self.add_text_input("gamma", "gamma", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['red', 'green', 'blue', 'name', 'white', 'gamma']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "make.rgb(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesMsgwindowBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'msgWindow'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "msgWindow"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("which", "which", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['type', 'which']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "msgWindow(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesN2mfrowBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'n2mfrow'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "n2mfrow"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("nr.plots", "nr.plots", tab="Parameters")
        self.add_text_input("asp", "asp", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['nr.plots', 'asp']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "n2mfrow(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesNclassFdBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'nclass.FD'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "nclass.FD"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("digits", "digits", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'digits']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "nclass.FD(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesNclassScottBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'nclass.scott'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "nclass.scott"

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
        chamada = "nclass.scott(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesNclassSturgesBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'nclass.Sturges'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "nclass.Sturges"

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
        chamada = "nclass.Sturges(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesPaletteBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'palette'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "palette"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("value", "value", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['value']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "palette(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesPaletteColorsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'palette.colors'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "palette.colors"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("palette", "palette", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")
        self.add_text_input("recycle", "recycle", tab="Parameters")
        self.add_text_input("names", "names", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'palette', 'alpha', 'recycle', 'names']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "palette.colors(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesPalettePalsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'palette.pals'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "palette.pals"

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
        chamada = "palette.pals(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesPdfBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'pdf'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "pdf"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("onefile", "onefile", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")
        self.add_text_input("fonts", "fonts", tab="Parameters")
        self.add_text_input("version", "version", tab="Parameters")
        self.add_text_input("paper", "paper", tab="Parameters")
        self.add_text_input("encoding", "encoding", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("fg", "fg", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("pagecentre", "pagecentre", tab="Parameters")
        self.add_text_input("colormodel", "colormodel", tab="Parameters")
        self.add_text_input("useDingbats", "useDingbats", tab="Parameters")
        self.add_text_input("useKerning", "useKerning", tab="Parameters")
        self.add_text_input("fillOddEven", "fillOddEven", tab="Parameters")
        self.add_text_input("compress", "compress", tab="Parameters")
        self.add_text_input("timestamp", "timestamp", tab="Parameters")
        self.add_text_input("producer", "producer", tab="Parameters")
        self.add_text_input("author", "author", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'width', 'height', 'onefile', 'family', 'title', 'fonts', 'version', 'paper', 'encoding', 'bg', 'fg', 'pointsize', 'pagecentre', 'colormodel', 'useDingbats', 'useKerning', 'fillOddEven', 'compress', 'timestamp', 'producer', 'author']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "pdf(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesPdfOptionsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'pdf.options'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "pdf.options"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("reset", "reset", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['reset']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "pdf.options(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesPdffontsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'pdfFonts'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "pdfFonts"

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
        chamada = "pdfFonts(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesPictexBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'pictex'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "pictex"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("debug", "debug", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("fg", "fg", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'width', 'height', 'debug', 'bg', 'fg']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "pictex(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesPngBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'png'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "png"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("units", "units", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("res", "res", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("restoreConsole", "restoreConsole", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("antialias", "antialias", tab="Parameters")
        self.add_text_input("symbolfamily", "symbolfamily", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['filename', 'width', 'height', 'units', 'pointsize', 'bg', 'res', 'family', 'restoreConsole', 'type', 'antialias', 'symbolfamily']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "png(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesPostscriptBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'postscript'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "postscript"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("onefile", "onefile", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")
        self.add_text_input("fonts", "fonts", tab="Parameters")
        self.add_text_input("encoding", "encoding", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("fg", "fg", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("horizontal", "horizontal", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("paper", "paper", tab="Parameters")
        self.add_text_input("pagecentre", "pagecentre", tab="Parameters")
        self.add_text_input("print.it", "print.it", tab="Parameters")
        self.add_text_input("command", "command", tab="Parameters")
        self.add_text_input("colormodel", "colormodel", tab="Parameters")
        self.add_text_input("useKerning", "useKerning", tab="Parameters")
        self.add_text_input("fillOddEven", "fillOddEven", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'onefile', 'family', 'title', 'fonts', 'encoding', 'bg', 'fg', 'width', 'height', 'horizontal', 'pointsize', 'paper', 'pagecentre', 'print.it', 'command', 'colormodel', 'useKerning', 'fillOddEven']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "postscript(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesPostscriptfontsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'postscriptFonts'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "postscriptFonts"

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
        chamada = "postscriptFonts(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesPsOptionsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'ps.options'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "ps.options"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("reset", "reset", tab="Parameters")
        self.add_text_input("override.check", "override.check", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['reset', 'override.check']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "ps.options(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesRainbowBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rainbow'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rainbow"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("s", "s", tab="Parameters")
        self.add_text_input("v", "v", tab="Parameters")
        self.add_text_input("start", "start", tab="Parameters")
        self.add_text_input("end", "end", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")
        self.add_text_input("rev", "rev", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 's', 'v', 'start', 'end', 'alpha', 'rev']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "rainbow(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesRecordgraphicsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'recordGraphics'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "recordGraphics"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("expr", "expr", tab="Parameters")
        self.add_text_input("list", "list", tab="Parameters")
        self.add_text_input("env", "env", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['expr', 'list', 'env']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "recordGraphics(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesRecordplotBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'recordPlot'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "recordPlot"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("load", "load", tab="Parameters")
        self.add_text_input("attach", "attach", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['load', 'attach']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "recordPlot(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class GrdevicesReplayplotBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'replayPlot'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "replayPlot"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("reloadPkgs", "reloadPkgs", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'reloadPkgs']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "replayPlot(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class GrdevicesRgbBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rgb'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rgb"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("red", "red", tab="Parameters")
        self.add_text_input("green", "green", tab="Parameters")
        self.add_text_input("blue", "blue", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")
        self.add_text_input("names", "names", tab="Parameters")
        self.add_text_input("maxColorValue", "maxColorValue", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['red', 'green', 'blue', 'alpha', 'names', 'maxColorValue']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "rgb(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesRgb2hsvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'rgb2hsv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "rgb2hsv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("r", "r", tab="Parameters")
        self.add_text_input("g", "g", tab="Parameters")
        self.add_text_input("b", "b", tab="Parameters")
        self.add_text_input("maxColorValue", "maxColorValue", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['r', 'g', 'b', 'maxColorValue']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "rgb2hsv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesSaveplotBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'savePlot'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "savePlot"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.IS_PLOT_NODE = True
        self.add_output("plot")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("device", "device", tab="Parameters")
        self.add_text_input("restoreConsole", "restoreConsole", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['filename', 'type', 'device', 'restoreConsole']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "savePlot(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("plot", "plot")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        return chamada

class GrdevicesSetepsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'setEPS'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "setEPS"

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
        chamada = "setEPS(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesSetgraphicseventenvBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'setGraphicsEventEnv'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "setGraphicsEventEnv"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("which", "which", tab="Parameters")
        self.add_text_input("env", "env", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['which', 'env']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "setGraphicsEventEnv(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesSetgraphicseventhandlersBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'setGraphicsEventHandlers'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "setGraphicsEventHandlers"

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
        chamada = "setGraphicsEventHandlers(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesSetpsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'setPS'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "setPS"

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
        chamada = "setPS(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesSvgBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'svg'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "svg"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("onefile", "onefile", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("antialias", "antialias", tab="Parameters")
        self.add_text_input("symbolfamily", "symbolfamily", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['filename', 'width', 'height', 'pointsize', 'onefile', 'family', 'bg', 'antialias', 'symbolfamily']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "svg(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesTerrainColorsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'terrain.colors'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "terrain.colors"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")
        self.add_text_input("rev", "rev", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'alpha', 'rev']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "terrain.colors(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesTiffBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'tiff'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "tiff"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("units", "units", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("compression", "compression", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("res", "res", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("restoreConsole", "restoreConsole", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("antialias", "antialias", tab="Parameters")
        self.add_text_input("symbolfamily", "symbolfamily", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['filename', 'width', 'height', 'units', 'pointsize', 'compression', 'bg', 'res', 'family', 'restoreConsole', 'type', 'antialias', 'symbolfamily']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "tiff(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesTopoColorsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'topo.colors'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "topo.colors"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("n", "n", tab="Parameters")
        self.add_text_input("alpha", "alpha", tab="Parameters")
        self.add_text_input("rev", "rev", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['n', 'alpha', 'rev']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "topo.colors(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesTrans3dBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'trans3d'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "trans3d"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("z", "z", tab="Parameters")
        self.add_text_input("pmat", "pmat", tab="Parameters")
        self.add_text_input("continuous", "continuous", tab="Parameters")
        self.add_text_input("verbose", "verbose", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'z', 'pmat', 'continuous', 'verbose']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "trans3d(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesType1fontBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'Type1Font'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "Type1Font"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("metrics", "metrics", tab="Parameters")
        self.add_text_input("encoding", "encoding", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['family', 'metrics', 'encoding']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "Type1Font(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesWinGraphBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'win.graph'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "win.graph"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['width', 'height', 'pointsize']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "win.graph(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesWinMetafileBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'win.metafile'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "win.metafile"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("filename", "filename", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("restoreConsole", "restoreConsole", tab="Parameters")
        self.add_text_input("xpinch", "xpinch", tab="Parameters")
        self.add_text_input("ypinch", "ypinch", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['filename', 'width', 'height', 'pointsize', 'family', 'restoreConsole', 'xpinch', 'ypinch']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "win.metafile(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesWinPrintBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'win.print'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "win.print"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("printer", "printer", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("antialias", "antialias", tab="Parameters")
        self.add_text_input("restoreConsole", "restoreConsole", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['width', 'height', 'pointsize', 'printer', 'family', 'antialias', 'restoreConsole']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "win.print(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesWindowsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'windows'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "windows"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("record", "record", tab="Parameters")
        self.add_text_input("rescale", "rescale", tab="Parameters")
        self.add_text_input("xpinch", "xpinch", tab="Parameters")
        self.add_text_input("ypinch", "ypinch", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("canvas", "canvas", tab="Parameters")
        self.add_text_input("gamma", "gamma", tab="Parameters")
        self.add_text_input("xpos", "xpos", tab="Parameters")
        self.add_text_input("ypos", "ypos", tab="Parameters")
        self.add_text_input("buffered", "buffered", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")
        self.add_text_input("restoreConsole", "restoreConsole", tab="Parameters")
        self.add_text_input("clickToConfirm", "clickToConfirm", tab="Parameters")
        self.add_text_input("fillOddEven", "fillOddEven", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("antialias", "antialias", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['width', 'height', 'pointsize', 'record', 'rescale', 'xpinch', 'ypinch', 'bg', 'canvas', 'gamma', 'xpos', 'ypos', 'buffered', 'title', 'restoreConsole', 'clickToConfirm', 'fillOddEven', 'family', 'antialias']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "windows(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesWindowsOptionsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'windows.options'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "windows.options"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("reset", "reset", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['reset']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "windows.options(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesWindowsfontBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'windowsFont'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "windowsFont"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("family", "family", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['family']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "windowsFont(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesWindowsfontsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'windowsFonts'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "windowsFonts"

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
        chamada = "windowsFonts(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesX11Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'x11'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "x11"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("display", "display", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("gamma", "gamma", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("canvas", "canvas", tab="Parameters")
        self.add_text_input("fonts", "fonts", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("xpos", "xpos", tab="Parameters")
        self.add_text_input("ypos", "ypos", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("antialias", "antialias", tab="Parameters")
        self.add_text_input("symbolfamily", "symbolfamily", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['display', 'width', 'height', 'pointsize', 'gamma', 'bg', 'canvas', 'fonts', 'family', 'xpos', 'ypos', 'title', 'type', 'antialias', 'symbolfamily']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "x11(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesX11Block(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'X11'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "X11"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("display", "display", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("gamma", "gamma", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("canvas", "canvas", tab="Parameters")
        self.add_text_input("fonts", "fonts", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("xpos", "xpos", tab="Parameters")
        self.add_text_input("ypos", "ypos", tab="Parameters")
        self.add_text_input("title", "title", tab="Parameters")
        self.add_text_input("type", "type", tab="Parameters")
        self.add_text_input("antialias", "antialias", tab="Parameters")
        self.add_text_input("symbolfamily", "symbolfamily", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['display', 'width', 'height', 'pointsize', 'gamma', 'bg', 'canvas', 'fonts', 'family', 'xpos', 'ypos', 'title', 'type', 'antialias', 'symbolfamily']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "X11(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesXfigBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'xfig'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "xfig"
    ARG_PROPERTY_MAP = {'width': 'arg_width', 'height': 'arg_height'}

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("file", "file", tab="Parameters")
        self.add_text_input("onefile", "onefile", tab="Parameters")
        self.add_text_input("encoding", "encoding", tab="Parameters")
        self.add_text_input("paper", "paper", tab="Parameters")
        self.add_text_input("horizontal", "horizontal", tab="Parameters")
        self.add_text_input("arg_width", "width", tab="Parameters")
        self.add_text_input("arg_height", "height", tab="Parameters")
        self.add_text_input("family", "family", tab="Parameters")
        self.add_text_input("pointsize", "pointsize", tab="Parameters")
        self.add_text_input("bg", "bg", tab="Parameters")
        self.add_text_input("fg", "fg", tab="Parameters")
        self.add_text_input("pagecentre", "pagecentre", tab="Parameters")
        self.add_text_input("defaultfont", "defaultfont", tab="Parameters")
        self.add_text_input("textspecial", "textspecial", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['file', 'onefile', 'encoding', 'paper', 'horizontal', 'width', 'height', 'family', 'pointsize', 'bg', 'fg', 'pagecentre', 'defaultfont', 'textspecial']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "xfig(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesXyCoordsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'xy.coords'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "xy.coords"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("xlab", "xlab", text='""', tab="Parameters")
        self.add_text_input("ylab", "ylab", text='""', tab="Parameters")
        self.add_text_input("log", "log", tab="Parameters")
        self.add_text_input("recycle", "recycle", tab="Parameters")
        self.add_text_input("setLab", "setLab", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'xlab', 'ylab', 'log', 'recycle', 'setLab']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "xy.coords(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesXytableBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'xyTable'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "xyTable"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("digits", "digits", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'digits']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "xyTable(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"

class GrdevicesXyzCoordsBlock(BaseBlock):
    """
    Bloco auto-gerado para a funcao R 'xyz.coords'.

    Esta classe segue um padrao simples:
    - Uma entrada opcional 'data'.
    - Uma saida inferida por categoria (data/result/plot).
    - Campos de texto para cada argumento da funcao.

    Observacao cientifica:
    Cada argumento eh tratado como string e inserido
    diretamente no script R. Isso permite flexibilidade,
    mas exige cuidado do usuario ao digitar expressao R.
    """

    NODE_NAME = "xyz.coords"

    def __init__(self) -> None:
        # Inicializa o bloco base.
        super().__init__()
        # Entrada principal (opcional).
        self.add_input("data")
        # Define porta de saida conforme categoria da funcao.
        self.add_output("result")
        self.add_text_input("x", "x", tab="Parameters")
        self.add_text_input("y", "y", tab="Parameters")
        self.add_text_input("z", "z", tab="Parameters")
        self.add_text_input("xlab", "xlab", text='""', tab="Parameters")
        self.add_text_input("ylab", "ylab", text='""', tab="Parameters")
        self.add_text_input("zlab", "zlab", tab="Parameters")
        self.add_text_input("log", "log", tab="Parameters")
        self.add_text_input("recycle", "recycle", tab="Parameters")
        self.add_text_input("setLab", "setLab", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        # Recupera a variavel de entrada, se existir.
        data_var = inputs.get("data")
        # Lista de argumentos que serao passados para a funcao R.
        args_parts = []
        # Flag para saber se usamos data_var em algum argumento.
        data_usado = False

        # Mapeia argumentos de forma deterministica.
        for arg in ['x', 'y', 'z', 'xlab', 'ylab', 'zlab', 'log', 'recycle', 'setLab']:
            # Caso especial: argumento 'data'.
            if arg == 'data' and data_var:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Caso especial: argumento 'x' se 'data' nao existir.
            if arg == 'x' and data_var and not data_usado:
                args_parts.append(f"{arg}={data_var}")
                data_usado = True
                continue

            # Usa o valor digitado pelo usuario.
            valor = self.get_texto(arg)
            if valor:
                args_parts.append(f"{arg}={valor}")

        # Se a entrada existe e nao foi usada, injeta como posicional.
        if data_var and not data_usado:
            args_parts.insert(0, data_var)

        # Monta a chamada R.
        chamada = "xyz.coords(" + ", ".join(args_parts) + ")"
        # Define a variavel de saida.
        out_var = outputs.get("result", "result")
        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.
        # Retorna a linha R final.
        return f"{out_var} <- {chamada}"