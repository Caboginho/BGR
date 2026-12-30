"""
Autor: George Silva Alves
Data: 22/03/2026
Descricao: Contexto de aplicacao responsavel por montar servicos, controllers e managers do BGR.
"""

from __future__ import annotations

from pathlib import Path

from statblocks.ai_assistant.data_profiler import DataProfiler
from statblocks.ai_assistant.stats_explainer import StatsExplainer
from statblocks.controllers import (
    BlockLibraryController,
    DidacticModeController,
    GraphController,
    HelpController,
    PropertiesController,
    ResultsController,
)
from statblocks.pipeline.pipeline_manager import PipelineManager
from statblocks.services import (
    DataContextService,
    ExamplesService,
    ExportService,
    ExecutionArtifactService,
    HelpCatalogService,
    NodePresentationService,
    PipelineValidationService,
    PackageService,
    PipelineExecutionService,
    PipelineTopologyService,
    PreviewService,
    ProjectService,
    RRuntimeService,
    RScriptBuilderService,
    NodeRegistryService,
    UserDataService,
)
from statblocks.ui import (
    BlocksDockManager,
    HelpDockManager,
    LayoutManager,
    MenuBarManager,
    NodeGraphBootstrapManager,
    PipelineDockManager,
    PropertiesDockManager,
    ResultsDockManager,
    ThemeManager,
    TopActionsManager,
)


class ApplicationContext:
    """Monta e injeta as dependencias de aplicacao na janela principal."""

    def __init__(self, window, project_root: Path, base_dir: Path) -> None:
        self._window = window
        self._project_root = Path(project_root)
        self._base_dir = Path(base_dir)

        self.pipeline = PipelineManager(window.graph)
        self.data_profiler = DataProfiler()
        self.stats_explainer = StatsExplainer()

        self.user_data_service = UserDataService(
            project_root=self._project_root,
            base_dir=self._base_dir,
        )
        self.preview_service = PreviewService(window)
        self.data_context_service = DataContextService(window)
        self.pipeline_topology_service = PipelineTopologyService(window)
        self.node_presentation_service = NodePresentationService(window)
        self.help_catalog_service = HelpCatalogService(window)
        self.execution_artifact_service = ExecutionArtifactService(window)
        self.r_runtime_service = RRuntimeService(window)
        self.r_script_builder_service = RScriptBuilderService(window)
        self.pipeline_validation_service = PipelineValidationService(window)
        self.pipeline_execution_service = PipelineExecutionService(window)
        self.project_service = ProjectService(window)
        self.export_service = ExportService(window)
        self.package_service = PackageService(window)
        self.examples_service = ExamplesService(window)
        self.node_registry_service = NodeRegistryService(window)

        self.graph_controller = GraphController(window)
        self.properties_controller = PropertiesController(window)
        self.didactic_mode_controller = DidacticModeController(window)
        self.help_controller = HelpController(window)
        self.results_controller = ResultsController(window)
        self.block_library_controller = BlockLibraryController(window)

        self.theme_manager = ThemeManager(window)
        self.layout_manager = LayoutManager(window)
        self.nodegraph_bootstrap_manager = NodeGraphBootstrapManager(window)
        self.results_dock_manager = ResultsDockManager(window)
        self.top_actions_manager = TopActionsManager(window)
        self.menu_bar_manager = MenuBarManager(window)
        self.blocks_dock_manager = BlocksDockManager(window)
        self.properties_dock_manager = PropertiesDockManager(window)
        self.help_dock_manager = HelpDockManager(window)
        self.pipeline_dock_manager = PipelineDockManager(window)

    def bind_to_window(self) -> None:
        """Injeta na janela os componentes montados pelo contexto."""
        w = self._window
        bindings = {
            "_pipeline": self.pipeline,
            "_data_profiler": self.data_profiler,
            "_stats_explainer": self.stats_explainer,
            "_user_data_service": self.user_data_service,
            "_preview_service": self.preview_service,
            "_data_context_service": self.data_context_service,
            "_pipeline_topology_service": self.pipeline_topology_service,
            "_node_presentation_service": self.node_presentation_service,
            "_help_catalog_service": self.help_catalog_service,
            "_execution_artifact_service": self.execution_artifact_service,
            "_r_runtime_service": self.r_runtime_service,
            "_r_script_builder_service": self.r_script_builder_service,
            "_pipeline_validation_service": self.pipeline_validation_service,
            "_pipeline_execution_service": self.pipeline_execution_service,
            "_project_service": self.project_service,
            "_export_service": self.export_service,
            "_package_service": self.package_service,
            "_examples_service": self.examples_service,
            "_node_registry_service": self.node_registry_service,
            "_graph_controller": self.graph_controller,
            "_properties_controller": self.properties_controller,
            "_didactic_mode_controller": self.didactic_mode_controller,
            "_help_controller": self.help_controller,
            "_results_controller": self.results_controller,
            "_block_library_controller": self.block_library_controller,
            "_theme_manager": self.theme_manager,
            "_layout_manager": self.layout_manager,
            "_nodegraph_bootstrap_manager": self.nodegraph_bootstrap_manager,
            "_results_dock_manager": self.results_dock_manager,
            "_top_actions_manager": self.top_actions_manager,
            "_menu_bar_manager": self.menu_bar_manager,
            "_blocks_dock_manager": self.blocks_dock_manager,
            "_properties_dock_manager": self.properties_dock_manager,
            "_help_dock_manager": self.help_dock_manager,
            "_pipeline_dock_manager": self.pipeline_dock_manager,
        }
        for name, value in bindings.items():
            setattr(w, name, value)
