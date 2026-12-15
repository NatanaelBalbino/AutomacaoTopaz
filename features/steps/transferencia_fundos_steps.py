"""Step definitions reutilizáveis para os cenários de Transferência de Fundos."""

from decimal import Decimal
from behave import given, then, when

from src.messages.transfer_messages import TransferMessages
from src.utils.data_builder import default_user_data, unique_username


def _snapshot_balances(context) -> None:
    context.overview_page.open_page()
    assert not context.overview_page.is_error_displayed(), (
        f"Erro inesperado em overview.htm: '{context.overview_page.get_error_message()}'"
    )
    balances, total = context.overview_page.get_balances()
    context.balances_before = balances
    context.total_before = total


def _resolve_account(context, label: str) -> str:
    if label == "X":
        return context.account_x
    if label == "Y":
        return context.account_y
    if label == "Z":
        return context.account_z
    raise ValueError(f"Conta desconhecida: {label}")


def _perform_transfer(context, amount_str: str, from_label: str, to_label: str) -> None:
    _snapshot_balances(context)
    from_acc = _resolve_account(context, from_label)
    to_acc = _resolve_account(context, to_label)
    context.last_from = from_acc
    context.last_to = to_acc
    context.last_amount_str = amount_str
    context.transfer_page.open_page()
    context.transfer_page.transfer(amount_str, from_acc, to_acc)


@given("que estou autenticado com um usuário contendo duas contas X e Y com saldo conhecido")
def step_setup_user_with_two_accounts(context):
    user_data = default_user_data(username=unique_username("tpztf"))
    context.register_page.open_page()
    context.register_page.fill_form(user_data)
    context.register_page.submit()
    assert "Customer Created" in context.register_page.page_title, (
        "Falha ao criar usuário para Transferência de Fundos."
    )

    context.overview_page.open_page()
    balances, _ = context.overview_page.get_balances()
    assert len(balances) >= 1, "Nenhuma conta inicial encontrada em overview.htm."
    context.account_x = next(iter(balances.keys()))

    context.open_account_page.open_page()
    context.account_y = context.open_account_page.create_account("CHECKING")
    _snapshot_balances(context)


@when('transfiro "{amount}" da conta {from_label} para a conta {to_label}')
@when('submeto uma transferência com Amount "{amount}" da conta {from_label} para a conta {to_label}')
def step_transfer_amount(context, amount, from_label, to_label):
    _perform_transfer(context, amount, from_label, to_label)


@when('submeto uma transferência com Amount "" da conta {from_label} para a conta {to_label}')
def step_transfer_empty_amount(context, from_label, to_label):
    _perform_transfer(context, "", from_label, to_label)


@when("transfiro 100% do saldo disponível da conta {from_label} para a conta {to_label}")
def step_transfer_full_balance(context, from_label, to_label):
    _snapshot_balances(context)
    acc = _resolve_account(context, from_label)
    full_amount = f"{context.balances_before[acc]:.2f}"
    _perform_transfer(context, full_amount, from_label, to_label)


@when("submeto uma transferência de valor acima do saldo disponível da conta {from_label} para a conta {to_label}")
def step_transfer_above_balance(context, from_label, to_label):
    _snapshot_balances(context)
    acc = _resolve_account(context, from_label)
    over_amount = f"{(context.balances_before[acc] + Decimal('0.01')):.2f}"
    _perform_transfer(context, over_amount, from_label, to_label)


@when('submeto uma transferência com Amount "{amount}" da conta {from_label} para a mesma conta {to_label}')
def step_transfer_same_account(context, amount, from_label, to_label):
    _perform_transfer(context, amount, from_label, to_label)


@when("abro uma nova conta Z em Open New Account")
def step_open_account_z(context):
    context.open_account_page.open_page()
    context.account_z = context.open_account_page.create_account("SAVINGS")


@when("acesso Transfer Funds verificando que a conta Z aparece nos seletores")
def step_verify_z_in_dropdowns(context):
    context.transfer_page.open_page()
    from_opts = context.transfer_page.get_available_from_accounts()
    to_opts = context.transfer_page.get_available_to_accounts()
    assert context.account_z in from_opts, f"Conta {context.account_z} ausente em From: {from_opts}"
    assert context.account_z in to_opts, f"Conta {context.account_z} ausente em To: {to_opts}"


@then("a transferência deve ser concluída com sucesso")
def step_verify_transfer_success(context):
    assert context.transfer_page.is_transfer_complete(), "Confirmação de transferência não exibida."
    expected_title = TransferMessages.TRANSFER_COMPLETE_TITLE
    actual_title = context.transfer_page.get_result_title()
    assert actual_title == expected_title, f"Esperado '{expected_title}', obtido '{actual_title}'"


@then("os saldos em Accounts Overview devem refletir o débito na origem, crédito no destino e Total preservado")
def step_verify_balances_math(context):
    transferred = Decimal(context.last_amount_str.strip())
    context.overview_page.open_page()
    assert not context.overview_page.is_error_displayed(), (
        f"Erro em overview.htm: {context.overview_page.get_error_message()}"
    )
    balances_after, total_after = context.overview_page.get_balances()

    expected_from = context.balances_before[context.last_from] - transferred
    expected_to = context.balances_before[context.last_to] + transferred
    assert balances_after[context.last_from] == expected_from, (
        f"Origem {context.last_from}: esperado {expected_from}, obtido {balances_after[context.last_from]}"
    )
    assert balances_after[context.last_to] == expected_to, (
        f"Destino {context.last_to}: esperado {expected_to}, obtido {balances_after[context.last_to]}"
    )
    assert total_after == context.total_before, (
        f"Total esperado {context.total_before}, obtido {total_after}"
    )


@then('a conta X deve ficar com saldo exato de "{expected_zero}" e a conta Y deve receber o montante integral')
def step_verify_origin_zeroed(context, expected_zero):
    step_verify_balances_math(context)
    balances_after, _ = context.overview_page.get_balances()
    assert balances_after[context.account_x] == Decimal(expected_zero), (
        f"Conta X deveria estar zerada ({expected_zero}), obtido {balances_after[context.account_x]}"
    )


@then("a transferência deve ser rejeitada com mensagem amigável de campo obrigatório sem erro interno do servidor")
@then("a transferência deve ser rejeitada com mensagem amigável de limite ou saldo sem erro interno do servidor")
@then("a transferência deve ser rejeitada com mensagem amigável de formato numérico inválido sem erro interno do servidor")
def step_verify_friendly_validation_no_500(context):
    assert not context.transfer_page.is_transfer_complete(), (
        "BUG: Transferência não deveria ter sido concluída."
    )
    assert context.transfer_page.is_error_displayed(), "Mensagem de validação esperada não exibida."
    #abaixo temos um trecho de código que é passível de se tornar ums função privada se aparecer
    #necessidade de usar mais vezes essa validação de internal error
    if context.transfer_page.is_error_displayed():
        msg = context.transfer_page.get_error_message()
        assert TransferMessages.INTERNAL_ERROR_SUBSTRING not in msg.lower(), (
            f"BUG: Servidor exibiu erro interno genérico '{msg}' em vez de validação amigável."
        )


@then("a transferência com valor zero deve ser rejeitada mantendo os saldos inalterados")
def step_verify_zero_rejected(context):
    assert not context.transfer_page.is_transfer_complete(), (
        "BUG: Sistema aceitou transferência de valor igual a 0."
    )


@then("a transferência negativa deve ser bloqueada sem inverter ou alterar os saldos")
def step_verify_negative_rejected(context):
    assert not context.transfer_page.is_transfer_complete(), (
        "BUG: Sistema aceitou transferência negativa e inverteu saldos."
    )


@then("a transferência por saldo insuficiente deve ser bloqueada sem gerar saldo negativo")
def step_verify_insufficient_funds_rejected(context):
    assert not context.transfer_page.is_transfer_complete(), (
        "BUG: Sistema permitiu transferência acima do saldo disponível gerando saldo negativo."
    )


@then("o sistema deve rejeitar mais de duas casas decimais ou manter Accounts Overview funcional sem erro HTTP 500")
def step_verify_decimals_no_http_500(context):
    context.overview_page.open_page()
    assert not context.overview_page.is_error_displayed(), (
        f"BUG: Accounts Overview retornou erro HTTP 500 após transferência com 3 casas decimais: "
        f"'{context.overview_page.get_error_message()}'"
    )


@then("a autotransferência deve ser impedida com mensagem de validação para contas distintas")
def step_verify_self_transfer_rejected(context):
    assert not context.transfer_page.is_transfer_complete(), (
        "BUG: Sistema permitiu autotransferência para a mesma conta."
    )


@then("a requisição maliciosa deve ser bloqueada sem executar script ou alterar saldos")
def step_verify_malicious_payload_blocked(context):
    assert not context.transfer_page.is_transfer_complete(), (
        "Transferência com payload malicioso não deveria ser concluída."
    )
    blocked = (
        context.transfer_page.is_waf_or_security_block_displayed()
        or context.transfer_page.is_error_displayed()
    )
    assert blocked, "Payload malicioso deveria ter sido bloqueado pelo WAF/servidor."
