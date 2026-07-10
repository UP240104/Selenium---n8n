from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from .base_page import BasePage


class WorkflowEditorPage(BasePage):
    """
    Page Object para la lista de workflows (/home/workflows) y el editor
    de un workflow individual. Selectores confirmados contra una instancia
    real de n8n.

    PRE-REQUISITO: debe existir ya un workflow guardado con el nombre
    definido en NOMBRE_WORKFLOW_BASE (tests/test_workflow_editor.py),
    creado a mano una sola vez desde la interfaz.
    """

    URL_LISTA = "/home/workflows"

    WORKFLOW_CARD = (By.CSS_SELECTOR, '[data-test-id="resources-list-item-workflow"]')
    NAME_PREVIEW = (By.CSS_SELECTOR, '[data-test-id="inline-edit-preview"]')
    NAME_INPUT = (By.CSS_SELECTOR, '[data-test-id="inline-edit-input"]')
    ADD_NODE_BUTTON = (By.CSS_SELECTOR, '[data-test-id="node-creator-plus-button"]')
    NODE_SEARCH_BAR = (By.CSS_SELECTOR, '[data-test-id="node-creator-search-bar"]')
    NDV_CLOSE_BUTTON = (By.CSS_SELECTOR, '[data-test-id="ndv-close-button"]')
    CANVAS_NODE = (By.CSS_SELECTOR, '[data-test-id="canvas-default-node"]')

    def abrir_lista_workflows(self, base_url):
        self.driver.get(f"{base_url}{self.URL_LISTA}")
        return self

    def abrir_workflow_por_nombre(self, nombre):
        self.wait_present(self.WORKFLOW_CARD, timeout=15)
        xpath = (
            f'//div[@data-test-id="resources-list-item-workflow" '
            f'and @data-resourcename="{nombre}"]'
        )
        self.wait_clickable((By.XPATH, xpath), timeout=15).click()
        self.wait_url_contains("/workflow/", timeout=15)
        return self

    def obtener_nombre_actual(self):
        return self.wait_visible(self.NAME_PREVIEW).text

    def renombrar_workflow(self, nuevo_nombre):
        self.wait_clickable(self.NAME_PREVIEW).click()
        campo = self.wait_visible(self.NAME_INPUT)
        campo.clear()
        campo.send_keys(nuevo_nombre)
        campo.send_keys(Keys.ENTER)
        return self

    def agregar_nodo(self, nombre_nodo):
        self.wait_clickable(self.ADD_NODE_BUTTON).click()
        buscador = self.wait_visible(self.NODE_SEARCH_BAR)
        buscador.send_keys(nombre_nodo)

        xpath = (
            f'//span[@data-test-id="node-creator-item-name" '
            f'and contains(text(), "{nombre_nodo}")]'
            f'/ancestor::div[@data-test-id="node-creator-node-item"]'
        )
        self.wait_clickable((By.XPATH, xpath)).click()
        self.wait_clickable(self.NDV_CLOSE_BUTTON).click()
        return self

    def hay_nodo_en_canvas(self):
        return self.is_visible(self.CANVAS_NODE, timeout=10)
