"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Servicos de aplicacao e infraestrutura do BGR.
"""

from .user_data_service import UserDataService, diretorio_base_execucao_global
from .bootstrap_service import (
    ocultar_console_qprocess,
    registrar_falha_fatal,
    registrar_trilha_startup,
    subprocess_sem_console_kwargs,
)
from .preview_service import PreviewService
from .pipeline_execution_service import PipelineExecutionService
from .project_service import ProjectService
from .export_service import ExportService
from .package_service import PackageService
from .r_runtime_service import RRuntimeService
from .examples_service import ExamplesService
from .node_registry_service import NodeRegistryService
from .pipeline_validation_service import PipelineValidationService
from .r_script_builder_service import RScriptBuilderService
from .data_context_service import DataContextService
from .pipeline_topology_service import PipelineTopologyService
from .node_presentation_service import NodePresentationService
from .help_catalog_service import HelpCatalogService
from .execution_artifact_service import ExecutionArtifactService
from .workers import (
    PackageSyncWorker,
    RHelpWorker,
    buscar_help_r_sync,
    carregar_help_cache_local,
    help_cache_path,
    ler_funcoes_cache_auto,
    salvar_help_cache_local,
)

__all__ = [
    "UserDataService",
    "diretorio_base_execucao_global",
    "registrar_falha_fatal",
    "registrar_trilha_startup",
    "subprocess_sem_console_kwargs",
    "ocultar_console_qprocess",
    "PreviewService",
    "PipelineExecutionService",
    "ProjectService",
    "ExportService",
    "PackageService",
    "RRuntimeService",
    "ExamplesService",
    "NodeRegistryService",
    "PipelineValidationService",
    "RScriptBuilderService",
    "DataContextService",
    "PipelineTopologyService",
    "NodePresentationService",
    "HelpCatalogService",
    "ExecutionArtifactService",
    "PackageSyncWorker",
    "RHelpWorker",
    "buscar_help_r_sync",
    "carregar_help_cache_local",
    "help_cache_path",
    "ler_funcoes_cache_auto",
    "salvar_help_cache_local",
]
