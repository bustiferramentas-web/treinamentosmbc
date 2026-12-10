# Projeto Lovable do Arsenal

- **ID:** `1eb65c3c-854c-4344-b758-f1d21b2ce743`
- **Preview:** https://id-preview--1eb65c3c-854c-4344-b758-f1d21b2ce743.lovable.app
- **Código-fonte:** vive no repositório do Lovable (sincronizado com o GitHub dele). Qualquer Claude com o conector Lovable lê com `list_files` / `read_file`. Não é o repositório `certidemy-maker` desta máquina (aquele é um gerador de certificados de outro assunto).
- **Stack:** TanStack Router (rotas em `src/routes/_authenticated/...`), React Query, Supabase, shadcn/ui, Tailwind, `react-markdown`, `sonner`.

## O que foi construído nesta fase

**Tela de revisão de treinamentos** — rota `/admin/revisao-treinamentos`, arquivo `src/routes/_authenticated/admin_.revisao-treinamentos.tsx`; link "Revisão de treinamentos" no painel admin (`src/routes/_authenticated/admin.tsx`). Só admin/super_admin entram (os demais são redirecionados para `/`).

- Lista à esquerda com busca, filtros (status, projeto, lote, com/sem vídeo, "só repetidos, conflitos e dados a confirmar"); contadores por status no topo.
- Detalhe à direita: título, descrição, vídeo do Drive embutido (`https://drive.google.com/file/d/<drive_id>/preview`), bloco **Conferência** (tipos dup / atualiza / conflito / erro / compl, com link para o outro número), conteúdo em markdown, fonte/corte/posição.
- Botões Aprovar (A), Reprovar (R), Regravar (G), Voltar para pendente; setas navegam; nota obrigatória para reprovar e regravar; ao decidir, pula para o próximo pendente. Grava `status`, `nota`, `decidido_por`, `decidido_em`.
- **Importação única:** quando a tabela está vazia aparece o botão "Importar seed_revisoes.json" (upsert em lotes de 40, por `num`). O arquivo está em `../03-dados/seed_revisoes.json`.
- **Nada é publicado automaticamente.** Aprovar só muda o status; a inserção em `treinamentos` é feita depois (ver `../00-LEIA-PRIMEIRO.md`, seção 7).

## Tabela

`0000_create_revisoes_treinamento.sql` (nesta pasta) é a migração criada pelo Lovable.

## Como pedir mudanças ao Lovable

Via conector: `send_message` para o projeto, em português, uma mudança por mensagem. O agente do Lovable recusa alterações diretas de dados; para dados use `query_database`. Se pedir DDL e o repositório tiver `drizzle/migrations`, peça ao agente do Lovable em vez de rodar DDL direto.

## Estado em 09/12/2026

`revisoes_treinamento`: 0 linhas (importação ainda não feita). `treinamentos`: 92 linhas.
