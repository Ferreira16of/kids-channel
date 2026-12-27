# Kids Channel — planejamento dos canais "pra grandinhos"

Decisão do Anthony em 27/12/2026: vai ter canais pra grandinhos sim, mas só
depois de conta, autorização dos responsáveis e idade resolvidos. Nada de
canal adulto solto na grade pública. Este documento é o planejamento, não
é implementação.

## O problema

Hoje o Kids Channel é aberto, sem conta: qualquer criança zapeia todos os
canais. Canal "pra grandinhos" (Adult Swim, South Park e afins) não pode
ficar nesse mesmo bolo. Quem libera tem que ser o responsável, sabendo o
que está liberando, e a criança sem autorização não pode nem tropeçar
nele zapeando.

## Base legal que manda no desenho

- **LGPD, art. 14**: dado de criança só com consentimento específico e em
  destaque de pelo menos um dos pais ou responsável legal, com esforço
  razoável pra verificar que quem consentiu é o responsável mesmo.
- **ECA Digital (Lei 15.211/2025, em vigor desde 17/03/2026)**: serviço
  voltado a criança ou de acesso provável por ela protege por padrão;
  conta de até 16 anos vinculada a um responsável legal; supervisão
  parental acessível; conteúdo proibido pra menor de 18 exige verificação
  de idade confiável a cada acesso, autodeclaração não vale.
- **Classificação indicativa brasileira**: Livre, 10, 12, 14, 16, 18.
  Cada canal da grade ganha a sua, e o perfil da criança só enxerga até a
  faixa que o responsável liberou.

Conclusão prática: **teto de 16 anos dentro do Kids Channel**. Conteúdo
18+ exigiria verificação de idade de verdade a cada acesso, o que não
combina com um site infantil nem com o custo zero do projeto. South Park
e similares ficam fora ou entram só se a classificação e a fonte oficial
permitirem dentro do teto, decisão caso a caso do Anthony.

## Desenho da conta

1. **Quem cria conta é o responsável**, nunca a criança. E-mail e senha,
   ou login Google. Conta de adulto é a única conta que existe.
2. **Perfis de filho dentro da conta**: nome ou apelido, ano de
   nascimento ou faixa etária, e o teto de classificação que o
   responsável libera pra aquele perfil. Sem documento, sem foto, sem
   dado da criança além do mínimo pra funcionar.
3. **PIN do responsável**: trocar de perfil pra um com teto maior, mexer
   nas liberações e ver a grade grandinhos pede o PIN. Zapear nunca
   atravessa o teto do perfil ativo.
4. **Consentimento registrado**: na criação do perfil, texto curto e em
   destaque do que é coletado e pra quê, aceite explícito do responsável,
   com data e versão do texto guardadas. Revogar apaga o perfil e os
   dados dele.
5. **Supervisão simples**: responsável vê perfis, tetos, favoritos e
   tempo de uso por perfil, e pode baixar o teto ou apagar tudo quando
   quiser. Configuração inicial sempre a mais protetiva.
6. **Sem conta, grade só Livre e 10** (a decidir): visitante sem login
   continua assistindo a grade infantil atual, sem ver canal grandinhos
   nem na lista.

## Fases

1. **Classificar a grade atual**: cada um dos 28 canais com classificação
   indicativa e categoria. Adult Swim sai da grade pública e vira o
   primeiro canal grandinhos, atrás de conta.
2. **Conta do responsável**: Supabase Auth (mesma stack gratuita do New
   Sports), cadastro, login, recuperação de senha, exclusão de conta.
3. **Perfis e PIN**: criar perfil de filho, teto por perfil, PIN do
   responsável, grade filtrada pelo perfil ativo.
4. **Consentimento e supervisão**: tela de aceite LGPD, registro do
   consentimento, painel do responsável, apagar perfil e conta.
5. **Grade grandinhos**: canais 12, 14 e 16 de fonte oficial, cada um
   conferido um a um (live de verdade, embed permitido, classificação).
6. **Textos e revisão**: termos de uso, política de privacidade em
   linguagem simples, e uma revisão jurídica antes de abrir pra público
   de verdade.

## Decisões que são do Anthony

- Teto de 16 confirmado, ou ele quer encarar verificação 18+ um dia?
- Visitante sem conta vê até Livre, até 10, ou a grade infantil inteira
  de hoje?
- Adult Swim continua sendo o canal grandinhos de estreia?
- South Park: fora de vez, ou só com conta de adulto fora do Kids
  Channel?
