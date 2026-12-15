# Gerador de SQL

Ferramenta web que criei com o Claude na minha rotina de QA para montar scripts T-SQL (SQL Server) a partir de planilha, texto colado ou estrutura digitada à mão, sem escrever tudo na mão.

**A planilha nunca sai da máquina de quem usa.** O arquivo é lido e o SQL é montado dentro do navegador: não existe servidor de processamento, upload nem chamada externa.

> Automatizar o repetitivo. Testar o que importa.

## O que ela faz

- Gera scripts de **INSERT**, **UPDATE**, **DELETE** e **CREATE TABLE**
- Lê dados de planilha (`.xlsx` e CSV), texto colado ou estrutura manual
- Trava de segurança: **exige WHERE** em UPDATE e DELETE
- Opção de transação com `TRY / CATCH` e `ROLLBACK` automático em caso de erro
- Campos de auditoria automáticos, configuráveis
- Tratamento de chave sequencial: IDENTITY, gravar ID da planilha ou MAX + 1 com lock
- Conferência de duplicidade com `NOT EXISTS` pela chave de negócio, para o script poder rodar duas vezes sem duplicar registro
- Cabeçalho no script com operação, tabela, origem dos dados e data
- Presets e histórico salvos no próprio navegador

## Como usar

Abra o `index.html` no navegador, ou acesse a versão publicada no GitHub Pages deste repositório.

1. Escolha a operação e informe schema e tabela.
2. Cole os dados, envie a planilha ou monte a estrutura à mão.
3. Confira as colunas, o sequencial e a chave de negócio.
4. Gere o script, revise com calma e só depois rode.

Antes de rodar UPDATE ou DELETE, rode primeiro o SELECT equivalente e confira a contagem de linhas. A ferramenta ajuda, mas quem decide o que é seguro executar sou eu, o QA.

## Por que eu fiz isso

No meu trabalho, montar script de carga e correção na mão era tarefa repetitiva e fácil de errar. Com o Claude, transformei esse processo numa ferramenta que a equipe usa no navegador, com as travas que eu queria como QA: sem WHERE não gera, com transação ligada e sem duplicar registro se rodar de novo.

Esta é a versão pública e limpa do projeto, só com exemplos genéricos.

---

**Marcos Vinicius Alves de Souza** — Quality Assurance | Product Owner | Playwright & Test Automation | Agile & AI  
[LinkedIn](https://www.linkedin.com/in/marcos-vinicius-alves-de-souza-a74727455) · [GitHub](https://github.com/mvsouza96)
