"""Step definitions reutilizáveis para os cenários de Login no ParaBank."""

from behave import given, then, when

from src.messages.login_messages import LoginMessages
from src.utils.data_builder import default_user_data, repeated_char_string, unique_username


def _register_user_for_login(context, data: dict[str, str]) -> bool:
    context.register_page.open_page()
    context.register_page.fill_form(data)
    context.register_page.submit()
    created = "Customer Created" in context.register_page.page_title
    context.register_page.logout_if_logged_in()
    context.login_page.open_home()
    return created


@given("que estou na página inicial de login do ParaBank")
@when("retorno à página inicial de login do ParaBank")
def step_open_login_home(context):
    context.login_page.open_home()


@given("que existe uma conta cadastrada apenas com espaços em branco no sistema")
def step_ensure_spaces_account(context):
    data = default_user_data(username="   ", password="   ")
    for field in ("First Name", "Last Name", "Address", "City", "State"):
        data[field] = "   "
    _register_user_for_login(context, data)


@given("que existe um usuário cadastrado com espaços nas extremidades do Username")
def step_ensure_spaced_username_account(context):
    base_user = unique_username("tpzsp")
    data = default_user_data(username=f" {base_user} ", password="Senha@123")
    data["First Name"] = "Spaced"
    data["Last Name"] = "User"
    assert _register_user_for_login(context, data), "Falha ao criar conta com espaços."
    context.spaced_user_base = base_user
    context.spaced_user_data = data


@given("que existe um usuário cadastrado com credenciais de 1 caractere")
def step_ensure_one_char_account(context):
    for char in ("Q", "X", "Z", "K", "W", "J", "V"):
        data = {
            "First Name": char,
            "Last Name": char,
            "Address": char,
            "City": char,
            "State": char,
            "Zip Code": "1",
            "Phone #": "1",
            "SSN": "1",
            "Username": char,
            "Password": char,
            "Confirm": char,
        }
        if _register_user_for_login(context, data):
            context.one_char_user = data
            return
    # Caso todas as letras já existam no ambiente compartilhado, usa 'Q' / 'Q'
    context.one_char_user = {"Username": "Q", "Password": "Q"}


@given("que existe um usuário cadastrado com Username igual ao Password")
def step_ensure_convenient_account(context):
    user = unique_username("tpzcv")
    data = default_user_data(username=user, password=user)
    data["First Name"] = "Conv"
    data["Last Name"] = "User"
    assert _register_user_for_login(context, data), "Falha ao criar conta conveniente."
    context.convenient_user = data


@given("que existe uma segunda conta cadastrada com senha distinta")
def step_ensure_second_account(context):
    data = default_user_data(username=unique_username("tpz_b"), password="Outra@456")
    data["First Name"] = "Carlos"
    data["Last Name"] = "Souza"
    assert _register_user_for_login(context, data), "Falha ao criar segunda conta."
    context.second_user = data


@when("realizo login com as credenciais válidas do usuário cadastrado")
def step_login_existing_valid(context):
    context.login_page.login(
        context.existing_user["Username"],
        context.existing_user["Password"]
    )


@when('realizo login informando Username "{username}" e Password "{password}"')
def step_login_explicit(context, username, password):
    context.login_page.login(username, password)


@when('realizo login informando Username "" e Password ""')
def step_login_both_empty(context):
    context.login_page.login("", "")


@when('realizo login informando Username "" e Password "{password}"')
def step_login_empty_username(context, password):
    context.login_page.login("", password)


@when('realizo login informando o Username cadastrado e Password ""')
def step_login_empty_password(context):
    context.login_page.login(context.existing_user["Username"], "")


@when('realizo login informando o Username cadastrado e Password "{password}"')
def step_login_existing_username_custom_password(context, password):
    context.login_page.login(context.existing_user["Username"], password)


@when("realizo login informando o Username cadastrado acrescido de espaços nas extremidades e a senha correta")
def step_login_existing_with_spaces(context):
    context.login_page.login(
        f" {context.existing_user['Username']} ",
        context.existing_user["Password"],
    )


@when("realizo login com o usuário de espaços omitindo os espaços das extremidades")
def step_login_spaced_user_without_spaces(context):
    context.login_page.login(
        context.spaced_user_base,
        context.spaced_user_data["Password"],
    )


@when("realizo login com o usuário de espaços mantendo os espaços nas extremidades")
def step_login_spaced_user_with_spaces(context):
    context.login_page.login(
        context.spaced_user_data["Username"],
        context.spaced_user_data["Password"],
    )


@when("realizo login com o Username cadastrado em maiúsculas e a senha correta")
def step_login_uppercase_username(context):
    context.login_page.login(
        context.existing_user["Username"].upper(),
        context.existing_user["Password"],
    )


@when("realizo login com o Username cadastrado exato e a senha em maiúsculas")
def step_login_uppercase_password(context):
    context.login_page.login(
        context.existing_user["Username"],
        context.existing_user["Password"].upper(),
    )


@when("realizo login com as credenciais de 1 caractere")
def step_login_one_char(context):
    context.login_page.login(
        context.one_char_user["Username"],
        context.one_char_user["Password"],
    )


@when("preencho os campos de login com strings de 255 caracteres")
def step_fill_login_255_chars(context):
    long_text = repeated_char_string("a", 255)
    context.login_page.fill_credentials(long_text, long_text)


@when("submeto o formulário de login")
def step_submit_login(context):
    context.login_page.submit_login()


@when('submeto login informando Username "{username}" e Password "{password}"')
def step_submit_login_payload(context, username, password):
    context.login_page.login(username, password)


@when("realizo login com as credenciais convenientes cadastradas")
def step_login_convenient(context):
    context.login_page.login(
        context.convenient_user["Username"],
        context.convenient_user["Password"],
    )


@when("realizo login informando o Username da primeira conta e a senha da segunda conta")
def step_login_cross_accounts(context):
    context.login_page.login(
        context.existing_user["Username"],
        context.second_user["Password"],
    )


@then("a saudação lateral deve exibir o nome completo do usuário cadastrado")
def step_verify_left_welcome_existing_user(context):
    expected = (
        f"Welcome {context.existing_user['First Name']} {context.existing_user['Last Name']}"
    )
    actual = context.login_page.get_left_menu_welcome()
    assert actual == expected, f"Saudação esperada '{expected}', obtida: '{actual}'"


@then('a saudação lateral deve exibir "{expected_text}" sem nome completo')
def step_verify_left_welcome_exact(context, expected_text):
    actual = context.login_page.get_left_menu_welcome()
    assert actual == expected_text, f"Saudação esperada '{expected_text}', obtida: '{actual}'"


@then("o título principal da área restrita deve ser o esperado")
def step_verify_overview_heading(context):
    actual = context.login_page.get_overview_heading()
    expected = LoginMessages.ACCOUNTS_OVERVIEW_HEADING
    assert actual == expected, f"Heading esperado '{expected}', obtido: '{actual}'"


@then("o login deve ser realizado com sucesso na área restrita")
def step_verify_login_success_area_restrita(context):
    expected = LoginMessages.ACCOUNTS_OVERVIEW_TITLE
    actual = context.login_page.page_title
    assert actual == expected, f"Título esperado '{expected}', obtido '{actual}'"


@then("o login deve falhar por credenciais obrigatórias vazias")
def step_verify_login_empty_credentials(context):
    actual_title = context.login_page.get_error_title()
    actual_msg = context.login_page.get_error_message()
    assert actual_title == LoginMessages.ERROR_TITLE, (
        f"Título esperado '{LoginMessages.ERROR_TITLE}', obtido '{actual_title}'"
    )
    assert actual_msg == LoginMessages.EMPTY_CREDENTIALS_ERROR, (
        f"Mensagem esperada '{LoginMessages.EMPTY_CREDENTIALS_ERROR}', obtida '{actual_msg}'"
    )


@then("o login deve falhar por credenciais inválidas")
def step_verify_login_invalid_credentials(context):
    actual_title = context.login_page.get_error_title()
    actual_msg = context.login_page.get_error_message()
    assert actual_title == LoginMessages.ERROR_TITLE, (
        f"Título esperado '{LoginMessages.ERROR_TITLE}', obtido '{actual_title}'"
    )
    assert actual_msg == LoginMessages.INVALID_CREDENTIALS_ERROR, (
        f"Mensagem esperada '{LoginMessages.INVALID_CREDENTIALS_ERROR}', obtida '{actual_msg}'"
    )


@then("os campos de login devem manter 255 caracteres sem truncamento")
def step_verify_login_inputs_255(context):
    user_len = len(context.login_page.get_username_value())
    pass_len = len(context.login_page.get_password_value())
    assert user_len == 255, f"Username deveria manter 255 chars, manteve {user_len}"
    assert pass_len == 255, f"Password deveria manter 255 chars, manteve {pass_len}"


@then("a requisição de login deve ser bloqueada por verificação de segurança sem autenticar")
def step_verify_login_waf_block(context):
    assert not context.login_page.is_logged_in(), "Não deveria ter autenticado."
    assert context.login_page.is_waf_or_security_block_displayed(), (
        f"Bloqueio de segurança/WAF esperado, mas título foi '{context.login_page.page_title}'"
    )


@then("o formulário de login deve estar visível novamente")
def step_verify_login_form_visible(context):
    assert context.login_page.is_login_form_visible(), (
        "Formulário de login deveria estar visível após Log Out."
    )
