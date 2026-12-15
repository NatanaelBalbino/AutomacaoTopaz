# Automação de Testes — Registro de Usuário, Login e Transferência de Fundos (ParaBank)

Projeto de automação de testes em **Python**, **Behave (BDD)** e **Selenium WebDriver** para as funcionalidades de **Registro de Usuário** ([register.htm](https://parabank.parasoft.com/parabank/register.htm)), **Login** ([index.htm](https://parabank.parasoft.com/parabank/index.htm)) e **Transferência de Fundos** ([transfer.htm](https://parabank.parasoft.com/parabank/transfer.htm)) da aplicação ParaBank.

> **Nota sobre Resultados Esperados e BUGs:** Os cenários automatizados validam o comportamento descrito na coluna **`Resultado Esperado`** dos relatórios exploratórios em `insights/`. Portanto, cenários classificados como **`Incorreto` (BUG)** falham intencionalmente na execução ao expor defeitos reais da aplicação ParaBank (como ausência de `trim()`, aceitação de valor negativo ou saldo insuficiente na transferência).

## O que está sendo testado

### 1. Registro de Usuário (`@registro`)
Os cenários automatizados implementam **exclusivamente os 18 cenários** documentados em [insights/TesteExploratórioRegistroDeUsuário.md](insights/TesteExploratórioRegistroDeUsuário.md), com resultados esperados alinhados à coluna **`Resultado Conforme Teste Exploratório`** e classificados em **3 níveis de prioridade**:

- **Tier 1 (`@tier1` — Smoke Test Crítico):**
  - **Cenário 1:** Cadastro completo com 11 campos válidos e validação de persistência em *Update Contact Info*.
  - **Cenário 2:** Submissão com todos os 11 campos vazios (10 erros de obrigatoriedade, `Phone #` opcional).
  - **Cenário 10:** Todos os campos obrigatórios válidos deixando apenas `Phone #` vazio.
  - **Cenário 11:** `Password` e `Confirm` divergentes.
  - **Cenário 13:** `Username` já existente no sistema.
- **Tier 2 (`@tier2` — Smoke Secundário / Regressão Essencial):**
  - **Cenário 3:** Preenchimento apenas de `Username` e `Password` sem `Confirm`.
  - **Cenário 9:** Caracteres especiais, acentuação e marcação `<script>` (bloqueio WAF / HTTP 403).
  - **Cenário 14:** `Username` já existente combinado com `Password` e `Confirm` divergentes (precedência de validação).
  - **Cenário 17:** `Username` com espaços nas extremidades e comportamento no login posterior.
  - **Cenário 18:** Omissão isolada de cada um dos 11 campos (`Esquema do Cenário`).
- **Tier 3 (`@tier3` — Regressão Completa / Contorno):**
  - **Cenário 4:** Campos de texto e credenciais preenchidos apenas com espaços em branco (`"   "`).
  - **Cenário 5:** Valores de comprimento mínimo (1 caractere).
  - **Cenário 6:** Strings longas de 255 caracteres e comportamento de erro no backend.
  - **Cenário 7:** Letras e símbolos em `Zip Code`, `Phone #` e `SSN`.
  - **Cenário 8:** Formatos variados/incompletos em `Zip Code`, `Phone #` e `SSN`.
  - **Cenário 12:** `Password` e `Confirm` iguais ao `Username`.
  - **Cenário 15:** `City`, `State` e `Zip Code` válidos individualmente, mas incoerentes entre si.
  - **Cenário 16:** Segundo usuário com mesmo `First Name`, `Last Name` e `SSN`, alterando apenas `Username`.

### 2. Login (`@login`)
Os cenários automatizados implementam **exclusivamente os 15 cenários** documentados em [insights/TesteExploratórioLogin.md](insights/TesteExploratórioLogin.md), classificados em **3 níveis de prioridade**:

- **Tier 1 (`@tier1` — Smoke Test Crítico):**
  - **Cenário 1:** Login válido com credenciais cadastradas e validação da saudação e título `Accounts Overview`.
  - **Cenário 2:** Submissão com `Username` e `Password` vazios (`Please enter a username and password.`).
  - **Cenário 5:** `Username` válido e `Password` incorreto (`The username and password could not be verified.`).
  - **Cenário 6:** `Username` inexistente e `Password` preenchido (mensagem genérica sem enumerar usuários).
  - **Cenário 14:** Reautenticação na mesma sessão após `Log Out` (login válido e inválido).
- **Tier 2 (`@tier2` — Smoke Secundário / Regressão Essencial):**
  - **Cenário 3:** Apenas `Username` preenchido e `Password` vazio.
  - **Cenário 4:** Apenas `Password` preenchido e `Username` vazio.
  - **Cenário 9:** Sensibilidade a maiúsculas e minúsculas (*case-sensitivity*) em `Username` e `Password`.
  - **Cenário 12:** Caracteres especiais e payloads SQLi/XSS (bloqueio WAF / HTTP 403).
  - **Cenário 15:** Combinação cruzada de `Username` da Conta A com `Password` da Conta B.
- **Tier 3 (`@tier3` — Regressão Completa / Contorno):**
  - **Cenário 7:** `Username` e `Password` preenchidos apenas com espaços em branco (`"   "`).
  - **Cenário 8:** `Username` com espaços nas extremidades (sem `trim()`).
  - **Cenário 10:** Credenciais de comprimento mínimo (1 caractere).
  - **Cenário 11:** Strings de 255 caracteres em `Username` e `Password`.
  - **Cenário 13:** Credenciais convenientes (`Username` igual ao `Password`).

### 3. Transferência de Fundos (`@transferencia`)
Os cenários automatizados implementam **exclusivamente os 15 cenários** documentados em [insights/TesteExploratórioTranferênciaDeFundos.md](insights/TesteExploratórioTranferênciaDeFundos.md), classificados em **3 níveis de prioridade**:

- **Tier 1 (`@tier1` — Smoke Test Crítico):**
  - **Cenário 1:** Transferência típica válida (`100.00`) com consistência subtrativa/somatória em `overview.htm`.
  - **Cenário 2:** Submissão com `Amount` vazio.
  - **Cenário 5:** Transferência com valor negativo (`-0.01`).
  - **Cenário 6:** Transferência de `100%` do saldo disponível da conta origem.
  - **Cenário 7:** Transferência acima do saldo disponível (`saldo + 0.01`).
  - **Cenário 13:** Sequência de transferências bidirecionais (X->Y e Y->X) e invariância do `Total`.
- **Tier 2 (`@tier2` — Smoke Secundário / Regressão Essencial):**
  - **Cenário 3:** Transferência com valor igual a zero (`0`).
  - **Cenário 4:** Menor valor monetário positivo (`0.01`).
  - **Cenário 8:** Valor com mais de duas casas decimais (`10.125`).
  - **Cenário 10:** Caracteres não numéricos e vírgula em `Amount` (`"abc"`, `"!@#$"`, `"100,50"`).
  - **Cenário 12:** Autotransferência selecionando a mesma conta em origem e destino.
  - **Cenário 14:** Abertura de nova conta em `openaccount.htm` e transferência imediata.
- **Tier 3 (`@tier3` — Regressão Completa / Contorno):**
  - **Cenário 9:** Número extremamente grande (`999999999999999`).
  - **Cenário 11:** Preenchimento de `Amount` apenas com espaços (`"   "`) e com espaços nas extremidades (`" 50 "`).
  - **Cenário 15:** Marcações HTML/SQL (`<script>alert(1)</script>` e `' OR '1'='1`) bloqueadas por segurança.

## Estrutura do Projeto

```text
AutomacaoTopaz/
├── .gitignore
├── behave.ini
├── requirements.txt
├── README.md
├── features/
│   ├── login.feature                      # 15 cenários de Login
│   ├── registro_usuario.feature           # 18 cenários de Registro de Usuário
│   ├── transferencia_fundos.feature       # 15 cenários de Transferência de Fundos
│   ├── environment.py                     # Hooks do Behave (WebDriver, sessão, screenshots e relatórios)
│   └── steps/
│       ├── login_steps.py
│       ├── registro_usuario_steps.py
│       └── transferencia_fundos_steps.py
├── insights/
│   ├── insightsLoginV1.md
│   ├── insightsRegistroDeUsuarioV1.md
│   ├── insightsTranferênciaDeFundosV1.md
│   ├── TesteExploratórioLogin.md
│   ├── TesteExploratórioRegistroDeUsuário.md
│   └── TesteExploratórioTranferênciaDeFundos.md
└── src/
    ├── config/settings.py
    ├── drivers/driver_factory.py
    ├── locators/
    │   ├── login_locators.py
    │   ├── open_account_locators.py
    │   ├── overview_locators.py
    │   ├── register_locators.py
    │   ├── transfer_locators.py
    │   └── update_contact_locators.py
    ├── messages/                      # Mensagens e títulos esperados centralizados
    │   ├── login_messages.py
    │   ├── register_messages.py
    │   └── transfer_messages.py
    ├── pages/
    │   ├── base_page.py
    │   ├── login_page.py
    │   ├── open_account_page.py
    │   ├── overview_page.py
    │   ├── register_page.py
    │   ├── transfer_page.py
    │   └── update_contact_page.py
    └── utils/
        ├── data_builder.py
        └── report_generator.py
```

## Preparação do Ambiente Local

### Pré-requisitos
- **Python 3.11+** instalado e disponível no `PATH`
- Pelo menos um dos navegadores instalados localmente: **Google Chrome**, **Mozilla Firefox** ou **Microsoft Edge**
  *(O Selenium Manager integrado ao Selenium >= 4.6 baixa e gerencia automaticamente os WebDrivers necessários.)*

### Criação e ativação do ambiente virtual (`.venv`) e instalação

#### Windows — CMD (Prompt de Comando)
```bat
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

#### Linux / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> **Alternativa sem ativar a `.venv`:** No Windows (PowerShell ou CMD), você também pode executar diretamente:
> ```powershell
> .\.venv\Scripts\behave.exe
> ```

## Como Executar Localmente

Com o ambiente virtual ativado:

### Executar todos os cenários (Chrome como padrão)
```powershell
behave
```

### Alternar entre Chrome, Firefox e Edge
Via parâmetro `-D browser=` do Behave:
```powershell
behave -D browser=chrome
behave -D browser=firefox
behave -D browser=edge
```

Ou via variável de ambiente `BROWSER`:
```powershell
$env:BROWSER="firefox"; behave
```

### Executar em modo Headless (sem abrir janela do navegador)
```powershell
behave -D browser=chrome -D headless=true
```

### Executar por Prioridade (Smoke Test / Regressão)
```powershell
behave "--tags=@tier1"
behave "--tags=@tier2"
behave "--tags=@tier3"
behave "--tags=@tier1,@tier2"
```

### Executar por Funcionalidade ou Cenário específico
```powershell
behave "--tags=@registro"
behave "--tags=@login"
behave "--tags=@transferencia"
behave "--tags=@registro_cenario1"
behave "--tags=@login_cenario1"
behave "--tags=@transferencia_cenario1"
```

### Validação de sintaxe (Dry-run)
```powershell
behave --dry-run
```

## Relatórios de Execução (HTML e PDF)

Por **padrão**, a automação executa **sem gerar relatórios** (para manter a execução mais rápida).

### Como ativar a geração de relatórios
Via parâmetro `-D report=true` do Behave:
```powershell
behave -D report=true
behave "--tags=@tier1" -D report=true
```

Ou via variável de ambiente `GENERATE_REPORTS`:
- **PowerShell:**
  ```powershell
  $env:GENERATE_REPORTS="true"; behave
  ```
- **CMD:**
  ```bat
  set GENERATE_REPORTS=true && behave
  ```

Quando ativada, ao final da execução do `behave`, é criado um diretório principal da execução em `reports/<dia><mes><ano><hora><minuto>_Automacao/` e, dentro dele, **um subdiretório separado por funcionalidade executada** (evitando misturar evidências de features diferentes):

```text
reports/
└── 141220262021_Automacao/
    ├── 141220262021_Login_SmokeTest_Tier1/
    │   ├── 141220262021_Login_SmokeTest_Tier1.html
    │   └── 141220262021_Login_SmokeTest_Tier1.pdf
    ├── 141220262021_RegistroDeUsuario_SmokeTest_Tier1/
    │   ├── 141220262021_RegistroDeUsuario_SmokeTest_Tier1.html
    │   └── 141220262021_RegistroDeUsuario_SmokeTest_Tier1.pdf
    └── 141220262021_TransferenciaDeFundos_SmokeTest_Tier1/
        ├── 141220262021_TransferenciaDeFundos_SmokeTest_Tier1.html
        └── 141220262021_TransferenciaDeFundos_SmokeTest_Tier1.pdf
```

Cada relatório contém:
- **`.html`**: Relatório visual interativo com resumo da execução (Total, Passaram, Falharam, Pulados, Taxa de Sucesso), **destaque por prioridade (Tier 1, Tier 2 e Tier 3)** tanto no painel de resumo quanto em cada cenário, índice clicável, detalhamento dos steps e screenshots completos embutidos.
- **`.pdf`**: Versão em PDF do mesmo relatório, pronta para compartilhamento ou anexo como evidência.

> **Observação:** O ParaBank (`parabank.parasoft.com`) é um ambiente de demonstração público compartilhado. Quando a geração de relatórios é ativada (`-D report=true`), as capturas de tela em tamanho completo são salvas em `screenshots/` seguindo exatamente a mesma hierarquia de pastas de `reports/` (`screenshots/<timestamp>_Automacao/<timestamp>_<Feature>_<tipoDeTeste>/`) e embutidas nos relatórios HTML/PDF.
