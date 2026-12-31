-- Jogar sem internet: recebe as cartas concluidas no celular e devolve as ineditas para guardar.
-- Continua passando so pelo servidor. Repetir o mesmo envio nao muda nada.
create function public.fa_sincronizar(p_user uuid, p_jogadas uuid[])
returns jsonb language plpgsql set search_path = '' as $$
declare e jsonb; lista jsonb;
begin
  insert into public.baralhos (user_id) values (p_user) on conflict do nothing;
  perform 1 from public.baralhos where user_id = p_user for update;
  insert into public.cartas_vistas (user_id, carta_id)
    select p_user, c.id from public.cartas c where c.id = any(p_jogadas) on conflict do nothing;
  update public.baralhos b set carta_atual = null where b.user_id = p_user
    and exists (select 1 from public.cartas_vistas v where v.user_id = p_user and v.carta_id = b.carta_atual);
  e := public.fa_estado(p_user);
  select coalesce(jsonb_agg(x.carta order by x.aberta desc, x.numero), '[]'::jsonb) into lista from (
    select c.numero, c.id::text = coalesce(e->'carta'->>'id', '') as aberta,
      jsonb_build_object('id', c.id, 'numero', c.numero, 'titulo', c.titulo, 'tipo', c.tipo,
        'dificuldade', c.dificuldade, 'frente', c.frente, 'resposta', c.resposta, 'comoFoi', c.como_foi,
        'fatos', c.fatos, 'dicas', c.dicas, 'imagem', c.imagem, 'imagemAlt', c.imagem_alt) as carta
    from public.cartas c
    where not exists (select 1 from public.cartas_vistas v where v.user_id = p_user and v.carta_id = c.id)
    order by aberta desc, c.numero limit 60) x;
  return jsonb_build_object('cartas', lista, 'restantes', e->'restantes', 'total', e->'total');
end $$;
revoke all on function public.fa_sincronizar(uuid, uuid[]) from public, anon, authenticated;
grant execute on function public.fa_sincronizar(uuid, uuid[]) to service_role;
