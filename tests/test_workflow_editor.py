import pytest
from pages.login_page import LoginPage
from pages.workflow_editor_page import WorkflowEditorPage

# Debe existir previamente este workflow guardado (creado a mano una vez
# desde la interfaz de n8n, con al menos un nodo Manual Trigger).
NOMBRE_WORKFLOW_BASE = "Workflow de prueba QA"


@pytest.fixture
def editor_logueado(driver, base_url, valid_credentials):
    """Deja el navegador logueado y listo para trabajar sobre el editor."""
    login_page = LoginPage(driver).open(base_url)
    login_page.login(valid_credentials["email"], valid_credentials["password"])
    assert login_page.is_login_successful(), "Precondición falló: no se pudo loguear"
    return WorkflowEditorPage(driver)


@pytest.mark.workflow
def test_renombrar_workflow(editor_logueado, base_url):
    """Caso VÁLIDO: renombrar un workflow existente debe reflejarse
    inmediatamente en el editor."""
    editor_logueado.abrir_lista_workflows(base_url)
    editor_logueado.abrir_workflow_por_nombre(NOMBRE_WORKFLOW_BASE)

    editor_logueado.renombrar_workflow("Workflow QA Renombrado")
    assert editor_logueado.obtener_nombre_actual() == "Workflow QA Renombrado"

    # dejar todo como estaba para no romper la siguiente corrida
    editor_logueado.renombrar_workflow(NOMBRE_WORKFLOW_BASE)


@pytest.mark.workflow
@pytest.mark.parametrize(
    "nombre_nodo",
    ["Edit Fields (Set)", "HTTP Request", "If"],
)
def test_agregar_nodo_data_driven(editor_logueado, base_url, nombre_nodo):
    """Caso DATA-DRIVEN: agregar distintos tipos de nodo debe reflejarse
    en el canvas."""
    editor_logueado.abrir_lista_workflows(base_url)
    editor_logueado.abrir_workflow_por_nombre(NOMBRE_WORKFLOW_BASE)

    editor_logueado.agregar_nodo(nombre_nodo)

    assert editor_logueado.hay_nodo_en_canvas(), (
        f"Se esperaba ver el nodo '{nombre_nodo}' en el canvas"
    )
