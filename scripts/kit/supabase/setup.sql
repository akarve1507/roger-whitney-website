-- 1. Change this email to the one the professor will sign in with. Add a line for each helper.
create table if not exists public.editors (email text primary key check (email = lower(email)));
insert into public.editors (email) values
  ('professor@example.com')
on conflict do nothing;

-- 2. What the admin saves
create table if not exists public.items (
  path text primary key check (path ~ '^[a-z]+/[A-Za-z0-9_/.-]+$'),
  data jsonb not null,
  changed timestamptz not null default now()
);

-- 3. Who may do what
create schema if not exists private;
create or replace function private.is_editor() returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (
    select 1 from auth.users u join public.editors e on e.email = lower(u.email)
    where u.id = auth.uid() and u.email_confirmed_at is not null
  )
$$;
revoke all on function private.is_editor() from public;
grant usage on schema private to authenticated;
grant execute on function private.is_editor() to authenticated;

create or replace function public.can_edit() returns boolean
language sql stable set search_path = '' as $$ select private.is_editor() $$;
revoke all on function public.can_edit() from public, anon;
grant execute on function public.can_edit() to authenticated;

alter table public.editors enable row level security;
alter table public.items enable row level security;
revoke all on public.editors, public.items from anon, authenticated;
grant select on public.items to anon, authenticated;
grant insert, update on public.items to authenticated;

drop policy if exists "Everyone reads the live website" on public.items;
create policy "Everyone reads the live website" on public.items for select to anon, authenticated using (path = 'site/home');
drop policy if exists "Editors read everything" on public.items;
create policy "Editors read everything" on public.items for select to authenticated using ((select private.is_editor()));
drop policy if exists "Editors add" on public.items;
create policy "Editors add" on public.items for insert to authenticated with check ((select private.is_editor()));
drop policy if exists "Editors change" on public.items;
create policy "Editors change" on public.items for update to authenticated using ((select private.is_editor())) with check ((select private.is_editor()));

-- 4. A place for photos and files. Anyone with a file's link can open it; only editors can add or remove one.
insert into storage.buckets (id, name, public, file_size_limit) values ('website', 'website', true, 52428800)
on conflict (id) do update set public = true, file_size_limit = 52428800;
drop policy if exists "Editors see website files" on storage.objects;
create policy "Editors see website files" on storage.objects for select to authenticated using (bucket_id = 'website' and (select private.is_editor()));
drop policy if exists "Editors add website files" on storage.objects;
create policy "Editors add website files" on storage.objects for insert to authenticated with check (bucket_id = 'website' and (select private.is_editor()));
drop policy if exists "Editors remove website files" on storage.objects;
create policy "Editors remove website files" on storage.objects for delete to authenticated using (bucket_id = 'website' and (select private.is_editor()));

select 'Ready. These emails can change the website: ' || string_agg(email, ', ') as result from public.editors;
