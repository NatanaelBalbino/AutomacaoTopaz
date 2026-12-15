# language: pt
@registro
Funcionalidade: Registro de Usuário no ParaBank
  Cenários automatizados correspondentes exclusivamente aos 18 cenários
  do arquivo insights/TesteExploratórioRegistroDeUsuário.md, classificados por prioridade (@tier1, @tier2, @tier3).

  Contexto:
    Dado que estou na página de registro de usuário do ParaBank

  @tier1 @registro_cenario1
  Cenário: Cenário 1 - Cadastro completo com dados válidos e verificação em Update Contact Info
    Quando preencho os 11 campos do formulário com dados válidos de um usuário padrão
    E submeto o formulário de registro
    Então o cadastro deve ser realizado com sucesso para o usuário criado
    E o menu lateral deve exibir a saudação padrão do usuário criado
    E os 7 campos de contato na página Update Contact Info devem corresponder aos dados enviados

  @tier1 @registro_cenario2
  Cenário: Cenário 2 - Submissão com todos os 11 campos completamente vazios
    Quando preencho todos os 11 campos do formulário vazios
    E submeto o formulário de registro
    Então devo permanecer na página de registro
    E devem ser exibidas as 10 mensagens de erro de obrigatoriedade dos campos

  @tier2 @registro_cenario3
  Cenário: Cenário 3 - Somente Username e Password preenchidos sem Confirm e demais campos vazios
    Quando preencho somente "Username" único e "Password" com "Senha@123" mantendo os demais campos vazios
    E submeto o formulário de registro
    Então devo permanecer na página de registro
    E devem ser exibidas as 8 mensagens de erro esperadas para ausência dos demais campos e confirmação
    E o campo "Username" deve preservar o valor informado e o campo "Password" deve estar vazio

  @tier3 @registro_cenario4
  Cenário: Cenário 4 - Campos de texto preenchidos apenas com espaços em branco e numéricos válidos
    Quando preencho os campos de texto e credenciais apenas com "   " e os campos numéricos com dados válidos
    E submeto o formulário de registro
    Então devo permanecer na página de registro
    E o sistema deve rejeitar strings compostas apenas por espaços em branco

  @tier3 @registro_cenario5
  Cenário: Cenário 5 - Valores de comprimento mínimo de 1 caractere
    Quando preencho os campos de texto e credenciais com 1 caractere e os numéricos com "1"
    E submeto o formulário de registro
    Então devo permanecer na página de registro
    E o sistema deve exigir comprimento mínimo adequado sem aceitar 1 caractere

  @tier3 @registro_cenario6
  Cenário: Cenário 6 - Strings muito longas de 255 caracteres
    Quando preencho os campos de texto e credenciais com strings de 255 caracteres e os numéricos válidos
    Então os inputs devem manter os 255 caracteres sem truncamento
    Quando submeto o formulário de registro
    Então devo permanecer na página de registro
    E não deve ser exibida a mensagem enganosa de usuário já existente

  @tier3 @registro_cenario7
  Cenário: Cenário 7 - Letras e símbolos nos campos numéricos Zip Code, Phone # e SSN
    Quando preencho "Zip Code" com "abcde", "Phone #" com "!@#$%" e "SSN" com "abc-de-fghi" e demais campos válidos
    E submeto o formulário de registro
    Então devo permanecer na página de registro
    E o sistema deve rejeitar letras e símbolos nos campos numéricos e formatados

  @tier3 @registro_cenario8
  Cenário: Cenário 8 - Formatos variados e incompletos em Zip Code, Phone # e SSN
    Quando preencho "Zip Code" com "12", "Phone #" com "123456789012345" e "SSN" com "1234" e demais campos válidos
    E submeto o formulário de registro
    Então devo permanecer na página de registro
    E o sistema deve rejeitar formatos incompletos ou fora do padrão em Zip Code, Phone # e SSN

  @tier2 @registro_cenario9
  Cenário: Cenário 9 - Caracteres especiais, acentuação e marcações HTML no formulário
    Quando preencho o formulário com "First Name" sendo "João", "Last Name" sendo "O'Connor" e "Address" sendo "Rua <script>alert(1)</script>"
    E submeto o formulário de registro
    Então a requisição deve ser bloqueada por verificação de segurança sem criar a conta

  @tier1 @registro_cenario10
  Cenário: Cenário 10 - Todos os campos obrigatórios válidos deixando apenas Phone # vazio
    Quando preencho todos os campos válidos deixando apenas "Phone #" vazio
    E submeto o formulário de registro
    Então o cadastro deve ser realizado com sucesso para o usuário criado

  @tier1 @registro_cenario11
  Cenário: Cenário 11 - Password e Confirm com valores diferentes entre si
    Quando preencho todos os campos válidos com "Password" igual a "Senha123" e "Confirm" igual a "Senha456"
    E submeto o formulário de registro
    Então devo permanecer na página de registro
    E deve ser exibida a mensagem de erro de senhas divergentes
    E os campos "Password" e "Confirm" devem estar vazios

  @tier3 @registro_cenario12
  Cenário: Cenário 12 - Password e Confirm iguais ao Username
    Quando preencho todos os campos válidos com "Password" e "Confirm" iguais ao "Username"
    E submeto o formulário de registro
    Então devo permanecer na página de registro
    E o sistema deve impedir senha igual ao Username por política de segurança

  @tier1 @registro_cenario13
  Cenário: Cenário 13 - Tentativa de registro com Username já existente no sistema
    Dado que já existe um usuário previamente cadastrado no sistema
    Quando preencho o formulário com esse mesmo "Username" existente e os demais campos válidos
    E submeto o formulário de registro
    Então devo permanecer na página de registro
    E deve ser exibida a mensagem de erro de usuário já existente

  @tier2 @registro_cenario14
  Cenário: Cenário 14 - Combinação de Username já existente com Password e Confirm diferentes
    Dado que já existe um usuário previamente cadastrado no sistema
    Quando preencho o formulário com esse mesmo "Username" existente, "Password" igual a "Senha123" e "Confirm" igual a "Senha456"
    E submeto o formulário de registro
    Então devo permanecer na página de registro
    E deve ser exibida apenas a mensagem de erro de senhas divergentes sem erro de usuário existente

  @tier3 @registro_cenario15
  Cenário: Cenário 15 - City, State e Zip Code válidos individualmente porém incoerentes entre si
    Quando preencho "City" com "Miami", "State" com "NY" e "Zip Code" com "90001" e demais campos válidos
    E submeto o formulário de registro
    Então devo permanecer na página de registro
    E o sistema deve rejeitar combinação geográfica incoerente entre City, State e Zip Code

  @tier3 @registro_cenario16
  Cenário: Cenário 16 - Segundo usuário com mesmo First Name, Last Name e SSN alterando apenas o Username
    Dado que já existe um usuário previamente cadastrado no sistema
    Quando preencho o formulário com os mesmos "First Name", "Last Name" e "SSN" do usuário existente e um novo "Username" único
    E submeto o formulário de registro
    Então devo permanecer na página de registro
    E o sistema deve impedir múltiplos cadastros com o mesmo SSN

  @tier2 @registro_cenario17
  Cenário: Cenário 17 - Username com espaços no início e no fim e validação no login posterior
    Quando preencho todos os campos válidos com "Username" contendo espaços no início e no fim
    E submeto o formulário de registro
    Então o cadastro deve ser realizado com sucesso exibindo o "Username" sem espaços visíveis na confirmação
    Quando realizo logout da sessão atual
    E tento realizar login com o "Username" sem espaços
    Então o login deve ser realizado com sucesso na área restrita

  @tier2 @registro_cenario18
  Esquema do Cenário: Cenário 18 - Omissão isolada de apenas um campo mantendo os outros 10 válidos
    Quando preencho todos os campos válidos deixando apenas "<campo_omitido>" vazio
    E submeto o formulário de registro
    Então o resultado da omissão de "<campo_omitido>" deve estar conforme a regra esperada

    Exemplos:
      | campo_omitido |
      | First Name    |
      | Last Name     |
      | Address       |
      | City          |
      | State         |
      | Zip Code      |
      | Phone #       |
      | SSN           |
      | Username      |
      | Password      |
      | Confirm       |
