# Testes Estruturados com Appium  
Aplicativo: Budget Watch – Módulo Transactions

## Objetivo
Automatizar testes funcionais relacionados ao fluxo de **Transactions** (Expenses e Revenues) do aplicativo Budget Watch, garantindo a validação das regras de negócio e comportamento esperado dos campos e operações.

## Escopo
As funcionalidades abaixo foram validadas conforme requisitos do aplicativo:
- Criar Expense e Revenue
- Editar registros existentes
- Remover registros
- Validações de campo
- Restrições de dados e formatos
- Bloqueio de duplicidade
- Upload de imagem opcional para Receipt

## Requisitos Validados
- Registro duplicado não permitido (erro: *Invalid Value*)
- Campos obrigatórios: **name** e **value**
- Campo **value** aceita valor zero
- Campos de texto com até 30 caracteres (erro: *Name Invalid*)
- Campo **value** aceita formatação monetária com ponto e até 20 caracteres (erro: *Value Invalid*)
- Data válida em passado, presente e futuro
- Receipt aceita apenas imagem (opcional)
- Nome não pode ser alterado na edição
- Remoção deve excluir da lista

## Ambiente e Ferramentas
| Ferramenta | Uso |
|-----------|-----|
| Appium | Automação mobile |
| Android Studio AVD | Emulador Android |
| Python + Pytest | Execução dos testes |
| Page Object Model | Organização do código |

## Estrutura do Projeto

📁 appium-tests

├─ pages/

├─ tests/

├─ utils/

└─ reports/


## Casos de Teste Automatizados
Total: **17 casos de teste**

| ID do Caso | Descrição | Resultado |
|------------|-----------|----------|
| TC01 a TC10 | Testes de criação e validações gerais | ✅ Passaram |
| **TC11** | Impedir duplicidade | ❌ Falhou |
| TC12 | Edição válida | ✅ Passou |
| **TC13** | Limite de caracteres | ❌ Falhou |
| **TC14** | Validação de formato e mensagem de erro | ❌ Falhou |
| **TC15** | Prevenção de alteração do nome na edição | ❌ Falhou |
| TC16 | Remoção de registro | ✅ Passou |
| **TC17** | Upload de imagem para Receipt | ❌ Falhou |

### Resumo da Execução
- ✅ **12 testes aprovados**
- ❌ **5 testes falharam**

## Observações de Falhas
As falhas indicam possível ausência de validação ou defeitos no aplicativo:
- Duplicidade não bloqueada
- Validação de tamanho de campos inconsistente
- Nome sendo alterado durante edição
- Formato monetário com validação insuficiente
- Problemas no envio de imagem no Receipt

## Evidências
- Vídeo de execução contendo todos os testes
- Relatório final de testes disponível na pasta **/reports**

---

## Conclusão
Os testes foram executados integralmente e identificaram cinco potenciais defeitos que devem ser avaliados pela equipe de desenvolvimento para correção futura.

Autora: Carla Oliveira
