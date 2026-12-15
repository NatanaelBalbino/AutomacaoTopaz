"""Step definitions reutilizáveis para os cenários de Registro de Usuário."""

from behave import given, then, when

from src.messages.register_messages import RegisterMessages
from src.utils.data_builder import (
    default_user_data,
    empty_user_data,
    repeated_char_string,
    unique_username,
)


def _fill_and_store(context, data: dict[str, str]) -> None:
    context.submitted_data = dict(data)
    context.created_username = data.get("Username", "")
    context.created_password = data.get("Password", "")
    context.register_page.fill_form(data)


def _assert_registration_success(context, expected_heading_username: str | None = None) -> None:
    page = context.register_page
    if RegisterMessages.CUSTOMER_CREATED_TITLE_SUBSTRING not in page.page_title:
        errors = page.get_error_messages()
        raise AssertionError(
            f"Título esperado contendo '{RegisterMessages.CUSTOMER_CREATED_TITLE_SUBSTRING}', obtido: '{page.page_title}'. "
            f"Erros na tela: {errors}"
        )
    heading = page.get_welcome_heading()
    expected_user = (
        expected_heading_username
        if expected_heading_username is not None
        else context.created_username
    )
    assert heading == f"Welcome {expected_user}".strip() or heading == f"Welcome {expected_user}", (
        f"Heading esperado 'Welcome {expected_user}', obtido: '{heading}'"
    )
    success_msg = page.get_success_message()
    assert success_msg == RegisterMessages.REGISTRATION_SUCCESS_MSG, (
        f"Mensagem de sucesso inesperada: '{success_msg}'"
    )


@given("que estou na página de registro de usuário do ParaBank")
def step_open_register_page(context):
    context.register_page.open_page()


@given("que já existe um usuário previamente cadastrado no sistema")
def step_ensure_existing_user(context):
    if not getattr(context, "existing_user", None):
        user_data = default_user_data(username=unique_username("tpz_base"))
        context.register_page.open_page()
        context.register_page.fill_form(user_data)
        context.register_page.submit()
        assert "Customer Created" in context.register_page.page_title, (
            "Falha ao criar usuário base de pré-condição."
        )
        context.existing_user = user_data
        context.register_page.logout_if_logged_in()
        context.register_page.open_page()


@when("preencho os 11 campos do formulário com dados válidos de um usuário padrão")
def step_fill_all_valid(context):
    data = default_user_data(username=unique_username("tpz_i1"))
    _fill_and_store(context, data)
    context.existing_user = dict(data)


@when("preencho todos os 11 campos do formulário vazios")
def step_fill_all_empty(context):
    _fill_and_store(context, empty_user_data())


@when('preencho somente "Username" único e "Password" com "{password}" mantendo os demais campos vazios')
def step_fill_only_username_and_password(context, password):
    data = empty_user_data()
    data["Username"] = unique_username("tpz_i3")
    data["Password"] = password
    _fill_and_store(context, data)


@when('preencho os campos de texto e credenciais apenas com "{spaces}" e os campos numéricos com dados válidos')
def step_fill_text_with_spaces(context, spaces):
    data = default_user_data()
    for field in ("First Name", "Last Name", "Address", "City", "State", "Username", "Password", "Confirm"):
        data[field] = spaces
    _fill_and_store(context, data)


@when('preencho os campos de texto e credenciais com 1 caractere e os numéricos com "{num_char}"')
def step_fill_min_length(context, num_char):
    data = {
        "First Name": "A",
        "Last Name": "A",
        "Address": "A",
        "City": "A",
        "State": "A",
        "Zip Code": num_char,
        "Phone #": num_char,
        "SSN": num_char,
        "Username": "A",
        "Password": "A",
        "Confirm": "A",
    }
    _fill_and_store(context, data)


@when("preencho os campos de texto e credenciais com strings de 255 caracteres e os numéricos válidos")
def step_fill_255_chars(context):
    data = default_user_data()
    long_text = repeated_char_string("x", 255)
    long_user = repeated_char_string(unique_username("tpz_i6") + "_", 255)
    for field in ("First Name", "Last Name", "Address", "City", "State", "Password", "Confirm"):
        data[field] = long_text
    data["Username"] = long_user
    _fill_and_store(context, data)


@when('preencho "Zip Code" com "{zip_code}", "Phone #" com "{phone}" e "SSN" com "{ssn}" e demais campos válidos')
def step_fill_custom_contact_fields(context, zip_code, phone, ssn):
    data = default_user_data(username=unique_username("tpz_cf"))
    data["Zip Code"] = zip_code
    data["Phone #"] = phone
    data["SSN"] = ssn
    _fill_and_store(context, data)


@when('preencho o formulário com "First Name" sendo "{first_name}", "Last Name" sendo "{last_name}" e "Address" sendo "{address}"')
def step_fill_special_chars(context, first_name, last_name, address):
    data = default_user_data(username=unique_username("tpz_i9"))
    data["First Name"] = first_name
    data["Last Name"] = last_name
    data["Address"] = address
    data["City"] = "São Paulo"
    data["State"] = "SP"
    data["Zip Code"] = "01001-000"
    data["Phone #"] = "11999998888"
    _fill_and_store(context, data)


@when('preencho todos os campos válidos deixando apenas "{field_name}" vazio')
def step_fill_valid_omitting_one(context, field_name):
    data = default_user_data(username=unique_username("tpz_omit"))
    data[field_name] = ""
    _fill_and_store(context, data)


@when('preencho todos os campos válidos com "Password" igual a "{password}" e "Confirm" igual a "{confirm}"')
def step_fill_mismatched_passwords(context, password, confirm):
    data = default_user_data(username=unique_username("tpz_i11"), password=password)
    data["Confirm"] = confirm
    _fill_and_store(context, data)


@when('preencho todos os campos válidos com "Password" e "Confirm" iguais ao "Username"')
def step_fill_password_equals_username(context):
    username = unique_username("tpz_i12")
    data = default_user_data(username=username, password=username)
    _fill_and_store(context, data)


@when('preencho o formulário com esse mesmo "Username" existente e os demais campos válidos')
def step_fill_existing_username(context):
    data = default_user_data(username=context.existing_user["Username"])
    _fill_and_store(context, data)


@when('preencho o formulário com esse mesmo "Username" existente, "Password" igual a "{password}" e "Confirm" igual a "{confirm}"')
def step_fill_existing_username_and_mismatched_pass(context, password, confirm):
    data = default_user_data(username=context.existing_user["Username"], password=password)
    data["Confirm"] = confirm
    _fill_and_store(context, data)


@when('preencho "City" com "{city}", "State" com "{state}" e "Zip Code" com "{zip_code}" e demais campos válidos')
def step_fill_incoherent_address(context, city, state, zip_code):
    data = default_user_data(username=unique_username("tpz_i15"))
    data["City"] = city
    data["State"] = state
    data["Zip Code"] = zip_code
    _fill_and_store(context, data)


@when('preencho o formulário com os mesmos "First Name", "Last Name" e "SSN" do usuário existente e um novo "Username" único')
def step_fill_same_person_new_username(context):
    data = default_user_data(username=unique_username("tpz_i16"))
    data["First Name"] = context.existing_user["First Name"]
    data["Last Name"] = context.existing_user["Last Name"]
    data["SSN"] = context.existing_user["SSN"]
    _fill_and_store(context, data)


@when('preencho todos os campos válidos com "Username" contendo espaços no início e no fim')
def step_fill_username_with_surrounding_spaces(context):
    base_user = unique_username("tpz_i17")
    data = default_user_data(username=f" {base_user} ")
    context.trimmed_username = base_user
    _fill_and_store(context, data)


@when("submeto o formulário de registro")
def step_submit_register(context):
    context.register_page.submit()


@when("realizo logout da sessão atual")
def step_logout(context):
    context.register_page.logout_if_logged_in()


@when('tento realizar login com o "Username" sem espaços')
def step_login_without_spaces(context):
    context.login_page.login(context.trimmed_username, context.created_password)


@when('tento realizar login com o "Username" mantendo os espaços nas extremidades')
def step_login_with_spaces(context):
    context.login_page.login(context.created_username, context.created_password)


@then("o cadastro deve ser realizado com sucesso para o usuário criado")
def step_verify_success(context):
    _assert_registration_success(context)


@then("o cadastro deve ser realizado com sucesso sem aplicar trim")
def step_verify_success_spaces(context):
    page = context.register_page
    assert "Customer Created" in page.page_title, (
        f"Título esperado contendo 'Customer Created', obtido: '{page.page_title}'"
    )
    assert page.get_welcome_heading().startswith("Welcome"), (
        f"Heading inesperado: '{page.get_welcome_heading()}'"
    )
    assert page.get_success_message() == "Your account was created successfully. You are now logged in."


@then('o cadastro deve ser realizado com sucesso exibindo o "Username" sem espaços visíveis na confirmação')
def step_verify_success_trimmed_html(context):
    _assert_registration_success(context, expected_heading_username=context.trimmed_username)


@then("o menu lateral deve exibir a saudação padrão do usuário criado")
def step_verify_left_greeting_standard(context):
    expected = RegisterMessages.WELCOME_STANDARD_USER
    actual = context.register_page.get_left_menu_welcome()
    assert actual == expected, f"Esperado '{expected}', obtido: '{actual}'"


@then("os 7 campos de contato na página Update Contact Info devem corresponder aos dados enviados")
def step_verify_update_contact_info(context):
    context.register_page.go_to_update_contact_info()
    persisted = context.update_contact_page.get_contact_data()
    for field, value in persisted.items():
        expected = context.submitted_data[field]
        assert value == expected, (
            f"Campo '{field}' em Update Contact Info: esperado '{expected}', obtido '{value}'"
        )


@then("devo permanecer na página de registro")
def step_verify_still_on_register(context):
    assert "register.htm" in context.register_page.current_url, (
        f"Esperado permanecer em register.htm, URL atual: '{context.register_page.current_url}'"
    )
    assert "Customer Created" not in context.register_page.page_title, (
        f"BUG: Cadastro não deveria ter sido concluído, mas obteve '{context.register_page.page_title}'."
    )


@then("devem ser exibidas as 10 mensagens de erro de obrigatoriedade dos campos")
def step_verify_all_10_required_errors(context):
    expected = RegisterMessages.ALL_REQUIRED_ERRORS
    actual = set(context.register_page.get_error_messages())
    assert actual == expected, f"Erros esperados: {expected}. Obtidos: {actual}"


@then("devem ser exibidas as 8 mensagens de erro esperadas para ausência dos demais campos e confirmação")
def step_verify_8_errors_insight3(context):
    expected = RegisterMessages.PARTIAL_CREDENTIALS_ERRORS
    actual = set(context.register_page.get_error_messages())
    assert actual == expected, f"Erros esperados: {expected}. Obtidos: {actual}"


@then('o campo "Username" deve preservar o valor informado e o campo "Password" deve estar vazio')
def step_verify_username_preserved_password_cleared(context):
    actual_user = context.register_page.get_field_value("Username")
    actual_pass = context.register_page.get_field_value("Password")
    assert actual_user == context.created_username, (
        f"Username esperado '{context.created_username}', obtido '{actual_user}'"
    )
    assert actual_pass == "", f"Password deveria estar vazio, obtido '{actual_pass}'"


@then("os inputs devem manter os 255 caracteres sem truncamento")
def step_verify_inputs_255_chars(context):
    for field in ("First Name", "Last Name", "Address", "City", "State", "Username", "Password", "Confirm"):
        actual_len = len(context.register_page.get_field_value(field))
        assert actual_len == 255, f"Campo '{field}' deveria ter 255 caracteres, tem {actual_len}"


@then("deve ser exibida a mensagem de erro de senhas divergentes")
def step_verify_password_mismatch_error(context):
    errors = context.register_page.get_error_messages()
    expected = RegisterMessages.PASSWORDS_MISMATCH_ERROR
    assert expected in errors, f"Erro esperado '{expected}' não encontrado em {errors}"


@then("deve ser exibida a mensagem de erro de usuário já existente")
def step_verify_username_exists_error(context):
    errors = context.register_page.get_error_messages()
    expected = RegisterMessages.USERNAME_EXISTS_ERROR
    assert expected in errors, f"Erro esperado '{expected}' não encontrado em {errors}"


@then("deve ser exibida apenas a mensagem de erro de senhas divergentes sem erro de usuário existente")
def step_verify_exclusive_mismatch_error(context):
    errors = context.register_page.get_error_messages()
    expected = RegisterMessages.PASSWORDS_MISMATCH_ERROR
    not_expected = RegisterMessages.USERNAME_EXISTS_ERROR
    assert expected in errors, f"Erro esperado '{expected}' não encontrado em {errors}"
    assert not_expected not in errors, (
        f"Erro '{not_expected}' não deveria ser exibido, mas apareceu em {errors}"
    )


@then('os campos "Password" e "Confirm" devem estar vazios')
def step_verify_passwords_cleared(context):
    assert context.register_page.get_field_value("Password") == ""
    assert context.register_page.get_field_value("Confirm") == ""


@then("a requisição deve ser bloqueada por verificação de segurança sem criar a conta")
def step_verify_waf_block(context):
    assert not context.register_page.is_logged_in(), "Conta não deveria ter sido criada."
    assert context.register_page.is_waf_or_security_block_displayed(), (
        f"Bloqueio de segurança/WAF esperado, mas título foi '{context.register_page.page_title}'"
    )


@then('o login deve falhar com o título "{expected_title}" e a mensagem "{expected_message}"')
def step_verify_login_failure(context, expected_title, expected_message):
    actual_title = context.login_page.get_error_title()
    actual_msg = context.login_page.get_error_message()
    assert actual_title == expected_title, f"Título esperado '{expected_title}', obtido '{actual_title}'"
    assert actual_msg == expected_message, f"Mensagem esperada '{expected_message}', obtida '{actual_msg}'"


@then('o login deve ser realizado com sucesso redirecionando para "{expected_title}"')
def step_verify_login_success(context, expected_title):
    assert context.login_page.page_title == expected_title, (
        f"Título esperado '{expected_title}', obtido '{context.login_page.page_title}'"
    )


@then("não deve ser exibida a mensagem enganosa de usuário já existente")
def step_verify_error_not_displayed(context):
    errors = context.register_page.get_error_messages()
    unexpected_error = RegisterMessages.USERNAME_EXISTS_ERROR
    assert unexpected_error not in errors, (
        f"BUG: Mensagem enganosa '{unexpected_error}' foi exibida para entrada com 255 caracteres."
    )


@then("o sistema deve rejeitar strings compostas apenas por espaços em branco")
@then("o sistema deve exigir comprimento mínimo adequado sem aceitar 1 caractere")
@then("o sistema deve rejeitar letras e símbolos nos campos numéricos e formatados")
@then("o sistema deve rejeitar formatos incompletos ou fora do padrão em Zip Code, Phone # e SSN")
@then("o sistema deve impedir senha igual ao Username por política de segurança")
@then("o sistema deve rejeitar combinação geográfica incoerente entre City, State e Zip Code")
@then("o sistema deve impedir múltiplos cadastros com o mesmo SSN")
def step_verify_validation_error_present(context):
    errors = context.register_page.get_error_messages()
    assert len(errors) > 0, "BUG: Sistema aceitou o cadastro sem exibir mensagens de validação."


@then('o resultado da omissão de "{field_name}" deve estar conforme a regra esperada')
def step_verify_omission_result(context, field_name):
    if field_name == "Phone #":
        _assert_registration_success(context)
    elif field_name == "Password":
        errors = context.register_page.get_error_messages()
        expected_pwd = RegisterMessages.REQUIRED_FIELD_ERRORS["Password"]
        mismatch = RegisterMessages.PASSWORDS_MISMATCH_ERROR
        assert expected_pwd in errors, f"Esperado '{expected_pwd}', obtido: {errors}"
        assert mismatch not in errors, f"Não deveria exibir '{mismatch}', obtido: {errors}"
    else:
        expected_error = RegisterMessages.REQUIRED_FIELD_ERRORS[field_name]
        errors = context.register_page.get_error_messages()
        assert expected_error in errors, f"Esperado '{expected_error}', obtido: {errors}"
