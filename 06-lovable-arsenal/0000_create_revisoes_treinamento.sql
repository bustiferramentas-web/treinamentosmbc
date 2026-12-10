CREATE TABLE public.revisoes_treinamento (
  num int PRIMARY KEY,
  lote int,
  titulo text,
  descricao text,
  conteudo_md text,
  fonte text,
  corte text,
  posicao text,
  projeto_slug text,
  funcao text,
  tem_video boolean,
  drive_id text,
  conferencia jsonb NOT NULL DEFAULT '[]'::jsonb,
  status text NOT NULL DEFAULT 'pendente' CHECK (status IN ('pendente','aprovado','reprovado','regravar')),
  nota text,
  decidido_por uuid,
  decidido_em timestamptz,
  treinamento_id uuid NULL REFERENCES public.treinamentos(id) ON DELETE SET NULL
);
GRANT SELECT, INSERT, UPDATE, DELETE ON public.revisoes_treinamento TO authenticated;
GRANT ALL ON public.revisoes_treinamento TO service_role;
ALTER TABLE public.revisoes_treinamento ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Admins gerenciam revisoes" ON public.revisoes_treinamento
  FOR ALL TO authenticated
  USING (public.has_role(auth.uid(),'admin') OR public.has_role(auth.uid(),'super_admin'))
  WITH CHECK (public.has_role(auth.uid(),'admin') OR public.has_role(auth.uid(),'super_admin'));
