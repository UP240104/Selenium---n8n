import pytest
from pages.login_page import LoginPage


@pytest.mark.auth
def test_login_valido(driver, base_url, valid_credentials):
    """Caso VÁLIDO: login correcto debe salir de /signin."""
    login_page = LoginPage(driver).open(base_url)
    login_page.login(valid_credentials["email"], valid_credentials["password"])

    assert login_page.is_login_successful(), (
        f"Se esperaba salir de /signin, URL actual: {login_page.get_current_url()}"
    )


@pytest.mark.auth
def test_login_credenciales_invalidas(driver, base_url, valid_credentials):
    """Caso ERROR: password incorrecto debe mostrar el toast rojo de error
    y no debe autenticar."""
    login_page = LoginPage(driver).open(base_url)
    login_page.login(valid_credentials["email"], "password_incorrecto_123")

    assert login_page.has_invalid_credentials_error(), (
        "Se esperaba el toast .el-notification--error con credenciales inválidas"
    )
    assert "/signin" in login_page.get_current_url()


@pytest.mark.auth
def test_login_correo_vacio(driver, base_url):
    """Caso FRONTERA: enviar el formulario sin correo debe mostrar
    validación 'This field is required' y no debe autenticar."""
    login_page = LoginPage(driver).open(base_url)
    login_page.ingresar_credenciales("", "cualquier_password")
    login_page.enviar_formulario()

    assert login_page.has_required_field_error(), (
        "Se esperaba el mensaje de campo obligatorio"
    )
    assert "/signin" in login_page.get_current_url()


@pytest.mark.auth
def test_login_password_vacio(driver, base_url, valid_credentials):
    """Caso FRONTERA: enviar el formulario sin password debe mostrar
    validación y no debe autenticar."""
    login_page = LoginPage(driver).open(base_url)
    login_page.ingresar_credenciales(valid_credentials["email"], "")
    login_page.enviar_formulario()

    assert login_page.has_required_field_error(), (
        "Se esperaba el mensaje de campo obligatorio"
    )
    assert "/signin" in login_page.get_current_url()


@pytest.mark.auth
@pytest.mark.parametrize(
    "email, password, caso",
    [
        ("noexiste@correo.com", "PasswordFalso123", "usuario inexistente"),
        ("email-sin-formato-valido", "cualquierPassword123", "email mal formado"),
        ("owner@example.com", "x", "password demasiado corto"),
    ],
)
def test_login_combinaciones_invalidas(driver, base_url, email, password, caso):
    """Caso DATA-DRIVEN: varias combinaciones inválidas, ninguna debe
    autenticar exitosamente."""
    login_page = LoginPage(driver).open(base_url)
    login_page.login(email, password)

    assert "/signin" in login_page.get_current_url(), (
        f"No debería autenticar con: {caso} (email='{email}')"
    )
