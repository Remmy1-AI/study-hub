-- Docket account + data deletion requests (https://mryeboah.study/delete-account)
-- Anon may INSERT only. No SELECT/UPDATE/DELETE for anon or authenticated;
-- the owner reviews requests with the service role (dashboard / server only).

create table if not exists public.deletion_requests (
  id uuid primary key default gen_random_uuid(),
  phone text not null,
  name text,
  note text,
  source text not null default 'web',
  status text not null default 'pending',
  created_at timestamptz not null default now(),
  processed_at timestamptz,
  constraint deletion_requests_phone_len check (char_length(phone) between 7 and 20),
  constraint deletion_requests_name_len check (name is null or char_length(name) <= 120),
  constraint deletion_requests_note_len check (note is null or char_length(note) <= 1000),
  constraint deletion_requests_source_len check (char_length(source) <= 40),
  constraint deletion_requests_status_chk check (status in ('pending', 'processing', 'done', 'rejected'))
);

create index if not exists deletion_requests_status_created_idx
  on public.deletion_requests (status, created_at desc);

alter table public.deletion_requests enable row level security;

revoke all on public.deletion_requests from anon, authenticated;
grant insert (phone, name, note, source) on public.deletion_requests to anon;

drop policy if exists "anon can insert deletion requests" on public.deletion_requests;
create policy "anon can insert deletion requests"
  on public.deletion_requests
  for insert
  to anon
  with check (status = 'pending' and processed_at is null);
