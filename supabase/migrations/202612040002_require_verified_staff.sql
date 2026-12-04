create or replace function public.has_staff_access()
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
  select exists (
    select 1
    from public.staff_roles r
    join auth.users u on u.id = r.user_id
    where r.user_id = auth.uid() and u.email_confirmed_at is not null
  );
$$;

create or replace function public.get_my_staff_role()
returns text
language sql
stable
security definer
set search_path = ''
as $$
  select r.role
  from public.staff_roles r
  join auth.users u on u.id = r.user_id
  where r.user_id = auth.uid() and u.email_confirmed_at is not null;
$$;

create or replace function public.has_admin_access()
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
  select exists (
    select 1
    from public.staff_roles r
    join auth.users u on u.id = r.user_id
    where r.user_id = auth.uid() and r.role = 'admin' and u.email_confirmed_at is not null
  );
$$;

revoke all on function public.has_staff_access() from public;
revoke all on function public.get_my_staff_role() from public;
revoke all on function public.has_admin_access() from public;
grant execute on function public.has_staff_access() to anon, authenticated;
grant execute on function public.get_my_staff_role() to authenticated;
grant execute on function public.has_admin_access() to authenticated;

notify pgrst, 'reload schema';
