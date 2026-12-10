## 6. Cruzar com o que já existe (conferência obrigatória)

Antes de fechar o lote, compare **cada treinamento novo contra todos os já entregues** (não só contra o lote anterior). Faça em duas passadas:

**Passada 1: candidatos.** Compare título, descrição e notas por tema (TF-IDF ou busca por termos-chave) e liste os pares mais parecidos, com a **data da call de origem** de cada um. Quem tem data mais nova tende a ser a versão vigente.

**Passada 2: veredito.** Leia o conteúdo dos pares candidatos e classifique cada relação:

| Tipo | Quando | O que fazer |
|---|---|---|
| **Repetido** | O novo repete a regra ou o passo a passo de um existente | Manter o mais completo; descartar ou fundir o outro |
| **Atualização** | O novo mostra um fluxo que mudou | Marcar o antigo como possivelmente desatualizado e dizer **quais passos** ficaram obsoletos |
| **Possível conflito** | Dois treinamentos mandam fazer coisas diferentes (regra, prazo, horário, quem resolve) | Não aprovar nenhum dos dois antes de confirmar com a Patrícia qual vale |
| **Dado a confirmar** | Número, preço, nome ou prazo confuso na transcrição | Marcar *(confirmar)* e listar no fechamento do lote |
| **Complementa** | Mesma sequência ou mesmo tema em partes | Sugerir fundir em uma aula só ou deixar um "Veja também" |

Regras:
- Nunca decida sozinho qual versão vale quando houver conflito de regra. Aponte, cite os dois números e pergunte.
- Para cada alerta, escreva a frase pronta que vai aparecer na tela de aprovação: tipo + número do outro treinamento + o motivo em uma ou duas linhas.
- Na tela de aprovação, cada treinamento mostra o bloco **Conferência** (com link para o outro) e há um filtro "Só repetidos, conflitos e dados a confirmar".
- Treinamento reprovado por duplicidade continua registrado (com a nota), para não ser refeito na próxima call.
- Ao fechar o lote, liste: o que repete, o que atualiza, os conflitos abertos e os dados a confirmar.
