# language: pt
@login
Funcionalidade: Login de Usuário no ParaBank
  Cenários automatizados correspondentes exclusivamente aos 15 cenários
  do arquivo insights/TesteExploratórioLogin.md, classificados por prioridade (@tier1, @tier2, @tier3).

  Contexto:
    Dado que estou na página inicial de login do ParaBank

  @tier1 @login_cenario1
  Cenário: Cenário 1 - Login válido com credenciais cadastradas
    Dado que já existe um usuário previamente cadastrado no sistema
    Quando realizo login com as credenciais válidas do usuário cadastrado
    Então o login deve ser realizado com sucesso na área restrita
    E a saudação lateral deve exibir o nome completo do usuário cadastrado
    E o título principal da área restrita deve ser o esperado

  @tier1 @login_cenario2
  Cenário: Cenário 2 - Submissão de login com Username e Password vazios
    Quando realizo login informando Username "" e Password ""
    Então o login deve falhar por credenciais obrigatórias vazias

  @tier2 @login_cenario3
  Cenário: Cenário 3 - Login apenas com Username preenchido e Password vazio
    Dado que já existe um usuário previamente cadastrado no sistema
    Quando realizo login informando o Username cadastrado e Password ""
    Então o login deve falhar por credenciais obrigatórias vazias

  @tier2 @login_cenario4
  Cenário: Cenário 4 - Login apenas com Password preenchido e Username vazio
    Quando realizo login informando Username "" e Password "Senha@123"
    Então o login deve falhar por credenciais obrigatórias vazias

  @tier1 @login_cenario5
  Cenário: Cenário 5 - Login com Username válido e Password incorreto
    Dado que já existe um usuário previamente cadastrado no sistema
    Quando realizo login informando o Username cadastrado e Password "SenhaErrada999"
    Então o login deve falhar por credenciais inválidas

  @tier1 @login_cenario6
  Cenário: Cenário 6 - Login com Username inexistente e Password preenchido
    Quando realizo login informando Username "nao_existe_998877" e Password "Senha@123"
    Então o login deve falhar por credenciais inválidas

  @tier3 @login_cenario7
  Cenário: Cenário 7 - Login com Username e Password preenchidos apenas com espaços em branco
    Dado que existe uma conta cadastrada apenas com espaços em branco no sistema
    Quando realizo login informando Username "   " e Password "   "
    Então o login deve falhar por credenciais obrigatórias vazias

  @tier3 @login_cenario8
  Cenário: Cenário 8 - Login com Username contendo espaços nas extremidades aplicando trim
    Dado que já existe um usuário previamente cadastrado no sistema
    E que existe um usuário cadastrado com espaços nas extremidades do Username
    Quando realizo login informando o Username cadastrado acrescido de espaços nas extremidades e a senha correta
    Então o login deve ser realizado com sucesso na área restrita
    Quando realizo logout da sessão atual
    E realizo login com o usuário de espaços omitindo os espaços das extremidades
    Então o login deve ser realizado com sucesso na área restrita

  @tier2 @login_cenario9
  Cenário: Cenário 9 - Sensibilidade a maiúsculas e minúsculas em Username e Password
    Dado que já existe um usuário previamente cadastrado no sistema
    Quando realizo login com o Username cadastrado em maiúsculas e a senha correta
    Então o login deve falhar por credenciais inválidas
    Quando retorno à página inicial de login do ParaBank
    E realizo login com o Username cadastrado exato e a senha em maiúsculas
    Então o login deve falhar por credenciais inválidas

  @tier3 @login_cenario10
  Cenário: Cenário 10 - Login com credenciais de comprimento mínimo de 1 caractere
    Dado que existe um usuário cadastrado com credenciais de 1 caractere
    Quando realizo login com as credenciais de 1 caractere
    Então o login deve ser realizado com sucesso na área restrita
    E o título principal da área restrita deve ser o esperado

  @tier3 @login_cenario11
  Cenário: Cenário 11 - Login com strings de 255 caracteres em Username e Password
    Quando preencho os campos de login com strings de 255 caracteres
    Então os campos de login devem manter 255 caracteres sem truncamento
    Quando submeto o formulário de login
    Então o login deve falhar por credenciais inválidas

  @tier2 @login_cenario12
  Cenário: Cenário 12 - Login com caracteres especiais e payloads SQLi/XSS
    Quando submeto login informando Username "' OR '1'='1" e Password "<script>alert(1)</script>"
    Então a requisição de login deve ser bloqueada por verificação de segurança sem autenticar
    Quando retorno à página inicial de login do ParaBank
    E submeto login informando Username "' OR '1'='1" e Password "Senha@123"
    Então a requisição de login deve ser bloqueada por verificação de segurança sem autenticar

  @tier3 @login_cenario13
  Cenário: Cenário 13 - Login com credenciais convenientes (Username igual ao Password)
    Dado que existe um usuário cadastrado com Username igual ao Password
    Quando realizo login com as credenciais convenientes cadastradas
    Então o login deve ser realizado com sucesso na área restrita
    E o título principal da área restrita deve ser o esperado

  @tier1 @login_cenario14
  Cenário: Cenário 14 - Reautenticação na mesma sessão após Log Out
    Dado que já existe um usuário previamente cadastrado no sistema
    Quando realizo login com as credenciais válidas do usuário cadastrado
    Então o login deve ser realizado com sucesso na área restrita
    Quando realizo logout da sessão atual
    Então o formulário de login deve estar visível novamente
    Quando realizo login com as credenciais válidas do usuário cadastrado
    Então o login deve ser realizado com sucesso na área restrita
    Quando realizo logout da sessão atual
    E realizo login informando o Username cadastrado e Password "SenhaInvalida14"
    Então o login deve falhar por credenciais inválidas

  @tier2 @login_cenario15
  Cenário: Cenário 15 - Combinação cruzada de Username da Conta A com Password da Conta B
    Dado que já existe um usuário previamente cadastrado no sistema
    E que existe uma segunda conta cadastrada com senha distinta
    Quando realizo login informando o Username da primeira conta e a senha da segunda conta
    Então o login deve falhar por credenciais inválidas
