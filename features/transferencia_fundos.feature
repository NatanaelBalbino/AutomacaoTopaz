# language: pt
@transferencia
Funcionalidade: Transferência de Fundos no ParaBank
  Cenários automatizados correspondentes exclusivamente aos 15 cenários
  do arquivo insights/TesteExploratórioTranferênciaDeFundos.md, classificados por prioridade (@tier1, @tier2, @tier3).

  Contexto:
    Dado que estou autenticado com um usuário contendo duas contas X e Y com saldo conhecido

  @tier1 @transferencia_cenario1
  Cenário: Cenário 1 - Transferência de valor típico válido entre contas X e Y com consistência matemática
    Quando transfiro "100.00" da conta X para a conta Y
    Então a transferência deve ser concluída com sucesso
    E os saldos em Accounts Overview devem refletir o débito na origem, crédito no destino e Total preservado

  @tier1 @transferencia_cenario2
  Cenário: Cenário 2 - Submissão de transferência com campo Amount vazio
    Quando submeto uma transferência com Amount "" da conta X para a conta Y
    Então a transferência deve ser rejeitada com mensagem amigável de campo obrigatório sem erro interno do servidor

  @tier2 @transferencia_cenario3
  Cenário: Cenário 3 - Transferência com valor igual a zero
    Quando submeto uma transferência com Amount "0" da conta X para a conta Y
    Então a transferência com valor zero deve ser rejeitada mantendo os saldos inalterados

  @tier2 @transferencia_cenario4
  Cenário: Cenário 4 - Transferência do menor valor monetário positivo (0.01)
    Quando transfiro "0.01" da conta X para a conta Y
    Então a transferência deve ser concluída com sucesso
    E os saldos em Accounts Overview devem refletir o débito na origem, crédito no destino e Total preservado

  @tier1 @transferencia_cenario5
  Cenário: Cenário 5 - Transferência com valor negativo (-0.01)
    Quando submeto uma transferência com Amount "-0.01" da conta X para a conta Y
    Então a transferência negativa deve ser bloqueada sem inverter ou alterar os saldos

  @tier1 @transferencia_cenario6
  Cenário: Cenário 6 - Transferência de 100% do saldo disponível da conta origem
    Quando transfiro 100% do saldo disponível da conta X para a conta Y
    Então a transferência deve ser concluída com sucesso
    E a conta X deve ficar com saldo exato de "0.00" e a conta Y deve receber o montante integral

  @tier1 @transferencia_cenario7
  Cenário: Cenário 7 - Transferência acima do saldo disponível na conta origem
    Quando submeto uma transferência de valor acima do saldo disponível da conta X para a conta Y
    Então a transferência por saldo insuficiente deve ser bloqueada sem gerar saldo negativo

  @tier2 @transferencia_cenario8
  Cenário: Cenário 8 - Transferência com mais de duas casas decimais (10.125)
    Quando submeto uma transferência com Amount "10.125" da conta Y para a conta X
    Então o sistema deve rejeitar mais de duas casas decimais ou manter Accounts Overview funcional sem erro HTTP 500

  @tier3 @transferencia_cenario9
  Cenário: Cenário 9 - Transferência com número extremamente grande (999999999999999)
    Quando submeto uma transferência com Amount "999999999999999" da conta Y para a conta X
    Então a transferência deve ser rejeitada com mensagem amigável de limite ou saldo sem erro interno do servidor

  @tier2 @transferencia_cenario10
  Cenário: Cenário 10 - Inserção de caracteres não numéricos e vírgula em Amount
    Quando submeto uma transferência com Amount "abc" da conta X para a conta Y
    Então a transferência deve ser rejeitada com mensagem amigável de formato numérico inválido sem erro interno do servidor
    Quando submeto uma transferência com Amount "!@#$" da conta X para a conta Y
    Então a transferência deve ser rejeitada com mensagem amigável de formato numérico inválido sem erro interno do servidor
    Quando submeto uma transferência com Amount "100,50" da conta X para a conta Y
    Então a transferência deve ser rejeitada com mensagem amigável de formato numérico inválido sem erro interno do servidor

  @tier3 @transferencia_cenario11
  Cenário: Cenário 11 - Preenchimento de Amount apenas com espaços e com espaços nas extremidades
    Quando submeto uma transferência com Amount "   " da conta X para a conta Y
    Então a transferência deve ser rejeitada com mensagem amigável de campo obrigatório sem erro interno do servidor
    Quando transfiro " 50 " da conta X para a conta Y
    Então a transferência deve ser concluída com sucesso

  @tier2 @transferencia_cenario12
  Cenário: Cenário 12 - Autotransferência selecionando a mesma conta em origem e destino
    Quando submeto uma transferência com Amount "50.00" da conta Y para a mesma conta Y
    Então a autotransferência deve ser impedida com mensagem de validação para contas distintas

  @tier1 @transferencia_cenario13
  Cenário: Cenário 13 - Sequência de transferências bidirecionais entre contas X e Y
    Quando transfiro "100.00" da conta X para a conta Y
    Então os saldos em Accounts Overview devem refletir o débito na origem, crédito no destino e Total preservado
    Quando transfiro "40.00" da conta Y para a conta X
    Então os saldos em Accounts Overview devem refletir o débito na origem, crédito no destino e Total preservado

  @tier2 @transferencia_cenario14
  Cenário: Cenário 14 - Abertura de nova conta em Open New Account e transferência imediata
    Quando abro uma nova conta Z em Open New Account
    E acesso Transfer Funds verificando que a conta Z aparece nos seletores
    E transfiro "25" da conta X para a conta Z
    Então a transferência deve ser concluída com sucesso
    E os saldos em Accounts Overview devem refletir o débito na origem, crédito no destino e Total preservado

  @tier3 @transferencia_cenario15
  Cenário: Cenário 15 - Inserção de marcações HTML/SQL em Amount bloqueada por segurança
    Quando submeto uma transferência com Amount "<script>alert(1)</script>" da conta X para a conta Y
    Então a requisição maliciosa deve ser bloqueada sem executar script ou alterar saldos
    Quando submeto uma transferência com Amount "' OR '1'='1" da conta X para a conta Y
    Então a requisição maliciosa deve ser bloqueada sem executar script ou alterar saldos
