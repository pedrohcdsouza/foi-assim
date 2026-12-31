-- Foi Assim: cartas, progresso por jogador e orcamento de geracao.
-- Todo acesso passa pelo servidor (service_role). O navegador nunca le estas tabelas,
-- porque o verso da carta e a resposta do jogo.

create table public.cartas (
  id uuid primary key default gen_random_uuid(),
  numero integer generated always as identity unique,
  titulo text not null,
  titulo_chave text not null unique,
  tipo text not null check (tipo in ('assassinato','acidente','azar','desastre')),
  dificuldade text not null check (dificuldade in ('facil','medio','dificil')),
  frente text not null,
  resposta text not null,
  como_foi text not null,
  fatos text[] not null check (array_length(fatos, 1) = 3),
  dicas text[] not null check (array_length(dicas, 1) = 2),
  imagem text not null,
  imagem_alt text not null,
  causa text not null,
  virada text not null,
  objeto_chave text not null,
  resumo_unico text not null,
  -- a mesma causa com a mesma virada e o mesmo objeto e a mesma historia
  assinatura text not null unique,
  cena jsonb,
  criada_em timestamptz not null default now()
);

create table public.baralhos (
  user_id uuid primary key references auth.users(id) on delete cascade,
  semente text,
  carta_atual uuid references public.cartas(id) on delete set null,
  atualizado_em timestamptz not null default now()
);

-- a chave primaria garante: um jogador nunca recebe duas vezes a mesma carta
create table public.cartas_vistas (
  user_id uuid not null references auth.users(id) on delete cascade,
  carta_id uuid not null references public.cartas(id) on delete cascade,
  vista_em timestamptz not null default now(),
  primary key (user_id, carta_id)
);

create table public.geracoes (
  id uuid primary key default gen_random_uuid(),
  pedida_por uuid references auth.users(id) on delete set null,
  situacao text not null default 'rodando' check (situacao in ('rodando','pronta','falhou')),
  tokens_reservados integer not null check (tokens_reservados > 0),
  tokens_usados integer check (tokens_usados >= 0),
  cartas_criadas integer not null default 0,
  erro text,
  criada_em timestamptz not null default now(),
  terminada_em timestamptz
);
create index geracoes_criada_em on public.geracoes (criada_em);
create index geracoes_pedida_por on public.geracoes (pedida_por);
create index cartas_vistas_carta on public.cartas_vistas (carta_id);
create index baralhos_carta on public.baralhos (carta_atual);

alter table public.cartas enable row level security;
alter table public.baralhos enable row level security;
alter table public.cartas_vistas enable row level security;
alter table public.geracoes enable row level security;
revoke all on public.cartas, public.baralhos, public.cartas_vistas, public.geracoes from anon, authenticated;
grant all on public.cartas, public.baralhos, public.cartas_vistas, public.geracoes to service_role;

-- Proxima inedita: na ordem 1..X, ou embaralhada pela semente do jogador.
create function public.fa_escolher(p_user uuid, p_semente text, p_fora uuid default null)
returns uuid language sql stable set search_path = '' as $$
  select c.id from public.cartas c
  where not exists (select 1 from public.cartas_vistas v where v.user_id = p_user and v.carta_id = c.id)
    and c.id is distinct from p_fora
  order by case when p_semente is null then null else md5(p_semente || c.id::text) end nulls first, c.numero
  limit 1
$$;

create function public.fa_estado(p_user uuid)
returns jsonb language plpgsql set search_path = '' as $$
declare b public.baralhos; restantes integer; total integer; carta jsonb;
begin
  insert into public.baralhos (user_id) values (p_user) on conflict do nothing;
  select * into b from public.baralhos where user_id = p_user for update;
  if b.carta_atual is null then
    b.carta_atual := public.fa_escolher(p_user, b.semente);
    update public.baralhos set carta_atual = b.carta_atual, atualizado_em = now() where user_id = p_user;
  end if;
  select count(*) into total from public.cartas;
  select count(*) into restantes from public.cartas c
    where c.id is distinct from b.carta_atual
      and not exists (select 1 from public.cartas_vistas v where v.user_id = p_user and v.carta_id = c.id);
  select jsonb_build_object('id', c.id, 'numero', c.numero, 'titulo', c.titulo, 'tipo', c.tipo,
    'dificuldade', c.dificuldade, 'frente', c.frente, 'resposta', c.resposta, 'comoFoi', c.como_foi,
    'fatos', c.fatos, 'dicas', c.dicas, 'imagem', c.imagem, 'imagemAlt', c.imagem_alt)
    into carta from public.cartas c where c.id = b.carta_atual;
  return jsonb_build_object('carta', carta, 'restantes', restantes, 'total', total, 'embaralhado', b.semente is not null);
end $$;

-- p_atual evita pular cartas quando o botao e tocado duas vezes.
create function public.fa_proxima(p_user uuid, p_atual uuid)
returns jsonb language plpgsql set search_path = '' as $$
declare b public.baralhos;
begin
  select * into b from public.baralhos where user_id = p_user for update;
  if found and b.carta_atual is not null and b.carta_atual = p_atual then
    insert into public.cartas_vistas (user_id, carta_id) values (p_user, p_atual) on conflict do nothing;
    update public.baralhos set carta_atual = null where user_id = p_user;
  end if;
  return public.fa_estado(p_user);
end $$;

-- Embaralha so as ineditas. A carta aberta volta para a pilha, sem contar como vista.
create function public.fa_embaralhar(p_user uuid)
returns jsonb language plpgsql set search_path = '' as $$
declare b public.baralhos; nova text := gen_random_uuid()::text;
begin
  insert into public.baralhos (user_id) values (p_user) on conflict do nothing;
  select * into b from public.baralhos where user_id = p_user for update;
  update public.baralhos set semente = nova,
    carta_atual = coalesce(public.fa_escolher(p_user, nova, b.carta_atual), b.carta_atual), atualizado_em = now()
    where user_id = p_user;
  return public.fa_estado(p_user);
end $$;

-- Reserva de orcamento. So libera se o gasto do mes, somado a este lote, couber em 50% do orcamento.
-- A trava impede que dois jogadores liberem dois lotes ao mesmo tempo.
create function public.fa_reservar_geracao(p_user uuid, p_estimativa integer, p_orcamento integer, p_lotes_por_dia integer)
returns jsonb language plpgsql set search_path = '' as $$
declare gasto bigint; novo uuid;
begin
  if p_estimativa <= 0 or p_orcamento <= 0 then return jsonb_build_object('liberada', false, 'motivo', 'sem_orcamento'); end if;
  perform pg_advisory_xact_lock(7420261231);
  update public.geracoes set situacao = 'falhou', erro = 'tempo esgotado', tokens_usados = tokens_reservados, terminada_em = now()
    where situacao = 'rodando' and criada_em < now() - interval '10 minutes';
  if exists (select 1 from public.geracoes where situacao = 'rodando') then
    return jsonb_build_object('liberada', false, 'motivo', 'em_andamento'); end if;
  if exists (select 1 from public.geracoes where situacao = 'falhou' and terminada_em > now() - interval '10 minutes') then
    return jsonb_build_object('liberada', false, 'motivo', 'falhou_ha_pouco'); end if;
  if (select count(*) from public.geracoes where pedida_por = p_user and criada_em > now() - interval '1 day') >= p_lotes_por_dia then
    return jsonb_build_object('liberada', false, 'motivo', 'limite_diario'); end if;
  select coalesce(sum(coalesce(tokens_usados, tokens_reservados)), 0) into gasto
    from public.geracoes where criada_em >= date_trunc('month', now());
  if (gasto + p_estimativa) * 2 > p_orcamento then
    return jsonb_build_object('liberada', false, 'motivo', 'limite_tokens', 'gasto', gasto); end if;
  insert into public.geracoes (pedida_por, tokens_reservados) values (p_user, p_estimativa) returning id into novo;
  return jsonb_build_object('liberada', true, 'id', novo, 'gasto', gasto);
end $$;

revoke all on function public.fa_escolher(uuid, text, uuid), public.fa_estado(uuid), public.fa_proxima(uuid, uuid),
  public.fa_embaralhar(uuid), public.fa_reservar_geracao(uuid, integer, integer, integer) from public, anon, authenticated;
grant execute on function public.fa_escolher(uuid, text, uuid), public.fa_estado(uuid), public.fa_proxima(uuid, uuid),
  public.fa_embaralhar(uuid), public.fa_reservar_geracao(uuid, integer, integer, integer) to service_role;
