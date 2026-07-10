from selenium.webdriver.common.by import By
from .base_page import BasePage


class WorkflowPage(BasePage):
    """
    Page Object para la lista de workflows (/home/workflows) y el editor
    de un workflow individual.

    PRE-REQUISITO: antes de correr las pruebas de este módulo, crea a mano
    en tu instancia de n8n dos workflows fijos (para no depender de datos
    que cambian):
      1. Un workflow que SIEMPRE ejecuta bien, ej. nombre
         "QA_Test_Workflow_Success" con un nodo Manual Trigger + un nodo Set.
      2. Un workflow que SIEMPRE falla, ej. nombre "QA_Test_Workflow_Error"
         con un nodo HTTP Request apuntando a una URL inválida
         (ej. https://esto-no-existe.invalid).

    NOTA: igual que en login_page.py, verifiquen los selectores con F12 la
    primera vez. Los XPath de texto asumen la interfaz de n8n en inglés
    ("Execute workflow"); si la tienen en español, ajusten el texto.
    """

    WORKFLOWS_LIST_PATH = "/home/workflows"

    # --- Locators -----------------------------------------------------
    WORKFLOW_CARD_BY_NAME = (
        By.XPATH,
        ".//*[contains(@class,'workflow-card') or contains(@class,'card')]"
        "//*[contains(text(), '{name}')]",
    )
    EXECUTE_BUTTON = (
        By.XPATH,
        "//button[contains(., 'Execute workflow') or contains(., 'Ejecutar')]",
    )
    TOAST_NOTIFICATION = (By.CSS_SELECTOR, ".el-notification, .el-message")
    TOAST_TITLE = (By.CSS_SELECTOR, ".el-notification__title, .el-message__content")
    SUCCESS_NODE_INDICATOR = (
        By.CSS_SELECTOR,
        "[class*='success'], [data-icon-name='checkCircle']",
    )
    ERROR_NODE_INDICATOR = (
        By.CSS_SELECTOR,
        "[class*='error'], [data-icon-name='exclamationTriangle']",
    )

    def open_list(self, base_url):
        self.driver.get(f"{base_url}{self.WORKFLOWS_LIST_PATH}")
        self.wait_present((By.TAG_NAME, "body"))
        return self

    def open_workflow_by_name(self, name):
        locator = (
            By.XPATH,
            f".//*[contains(@class,'workflow-card') or contains(@class,'card')]"
            f"//*[contains(text(), '{name}')]",
        )
        card = self.wait_clickable(locator, timeout=15)
        card.click()
        return self

    def execute_workflow(self):
        self.wait_clickable(self.EXECUTE_BUTTON, timeout=15).click()
        return self

    def wait_for_toast(self, timeout=15):
        """Espera cualquier notificación (éxito o error) tras ejecutar."""
        return self.wait_visible(self.TOAST_NOTIFICATION, timeout)

    def get_toast_text(self):
        try:
            return self.wait_visible(self.TOAST_TITLE, timeout=5).text
        except Exception:
            return ""

    def execution_has_error_indicator(self):
        return self.is_visible(self.ERROR_NODE_INDICATOR, timeout=10)

    def execution_has_success_indicator(self):
        return self.is_visible(self.SUCCESS_NODE_INDICATOR, timeout=10)
