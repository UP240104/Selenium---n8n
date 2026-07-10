from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from .base_page import BasePage


class LoginPage(BasePage):
    """
    Page Object para /signin. Selectores confirmados contra una instancia
    real de n8n (verificados por el equipo, no son suposición).
    """

    URL_PATH = "/signin"

    EMAIL_INPUT = (By.NAME, "emailOrLdapLoginId")
    PASSWORD_INPUT = (By.NAME, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, '[data-test-id="form-submit-button"]')
    ERROR_TOAST = (By.CSS_SELECTOR, ".el-notification--error")
    REQUIRED_FIELD_ERROR = (By.XPATH, "//*[contains(text(), 'This field is required')]")

    def open(self, base_url):
        self.driver.get(f"{base_url}{self.URL_PATH}")
        self.wait_visible(self.EMAIL_INPUT)
        return self

    def ingresar_credenciales(self, email, password):
        campo_email = self.wait_visible(self.EMAIL_INPUT)
        campo_email.clear()
        campo_email.send_keys(email)

        campo_password = self.driver.find_element(*self.PASSWORD_INPUT)
        campo_password.clear()
        campo_password.send_keys(password)
        return self

    def enviar_formulario(self):
        self.wait_clickable(self.SUBMIT_BUTTON).click()
        return self

    def login(self, email, password):
        self.ingresar_credenciales(email, password)
        self.enviar_formulario()
        return self

    def is_login_successful(self, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: "/signin" not in d.current_url
            )
            return True
        except Exception:
            return False

    def has_invalid_credentials_error(self):
        """Toast rojo que aparece con credenciales incorrectas."""
        return self.is_visible(self.ERROR_TOAST, timeout=10)

    def has_required_field_error(self):
        """Mensaje de validación cuando falta un campo obligatorio."""
        return self.is_visible(self.REQUIRED_FIELD_ERROR, timeout=10)

    def get_current_url(self):
        return self.driver.current_url
