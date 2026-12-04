create or replace function public.clear_current_session_tickets()
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_session public.enrollment_sessions%rowtype;
  v_ticket_count integer;
begin
  if not public.has_admin_access() then
    raise exception 'Administrator access is required to clear session tickets.' using errcode = '42501';
  end if;

  select * into v_session from public.enrollment_sessions where is_current for update;
  if not found then raise exception 'There is no active enrollment session.' using errcode = 'P0001'; end if;
  if v_session.status = 'ACTIVE' then
    raise exception 'Pause ticket requests before clearing previous tickets.' using errcode = 'P0001';
  end if;
  if exists (
    select 1 from public.queue_tickets
    where session_id = v_session.id
      and (status in ('CALLED', 'IN_SERVICE') or (status = 'COMPLETED' and step2_status = 'IN_SERVICE'))
  ) then
    raise exception 'Finish the student currently being served before clearing tickets.' using errcode = 'P0001';
  end if;

  select count(*) into v_ticket_count from public.queue_tickets where session_id = v_session.id;
  delete from public.queue_events
    where session_id = v_session.id
      and ticket_id in (select id from public.queue_tickets where session_id = v_session.id);
  delete from public.queue_tickets where session_id = v_session.id;
  insert into public.queue_events (session_id, event_type)
    values (v_session.id, 'TICKETS_CLEARED');

  return jsonb_build_object('ok', true, 'cleared_count', v_ticket_count);
end;
$$;

revoke all on function public.clear_current_session_tickets() from public;
grant execute on function public.clear_current_session_tickets() to authenticated;

notify pgrst, 'reload schema';
